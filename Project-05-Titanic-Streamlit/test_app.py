"""Run with python -m unittest -v from this folder."""
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest
from predictor import FEATURES, ROOT, estimate, load_pipeline, passenger_frame
from train import training_data


class PredictionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = load_pipeline()

    def test_project_four_split(self):
        train, test, _, labels = training_data()
        self.assertEqual(len(train), 712)
        self.assertEqual(len(test), 179)
        self.assertFalse(set(train.index) & set(test.index))
        self.assertEqual(self.model[0].statistics_[2], 28.5)
        self.assertEqual(int((self.model.predict(test) == labels).sum()), 139)

    def test_inputs_and_leaf_counts(self):
        for args in [("First", "Female", 1, 0), ("Third", "Male", 80, 512),
                     ("Second", "Female", 30, 26), ("Second", "Male", 30, 26)]:
            row = passenger_frame(*args)
            self.assertEqual(list(row.columns), FEATURES)
            self.assertEqual(row.iloc[0, 1], int(args[1] == "Female"))
            result = estimate(self.model, row)
            self.assertAlmostEqual(result.probability, result.survivors / result.count)

    def test_bad_input(self):
        for case in [("Fourth", "Male", 25, 30), ("First", None, 25, 30),
                     ("First", "Male", -1, 30), ("First", "Male", 81, 30),
                     ("Third", "Female", 40, float("nan")), ("Third", "Female", 40, 513)]:
            with self.assertRaises(ValueError):
                passenger_frame(*case)

    def test_widgets(self):
        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
        self.assertFalse(app.exception)
        initial = app.metric[0].value
        app.selectbox[0].select("Third")
        app.radio[0].set_value("Male")
        app.slider[0].set_value(45)
        app.slider[1].set_value(10)
        app.run()
        self.assertFalse(app.metric)
        app.button[0].click().run()
        self.assertFalse(app.exception)
        expected = estimate(self.model, passenger_frame("Third", "Male", 45, 10))
        self.assertEqual(app.metric[0].value, f"{expected.probability:.1%}")
        app.button[1].click().run()
        self.assertEqual(app.metric[0].value, initial)

    def test_missing_model(self):
        import streamlit as st
        st.cache_resource.clear()
        with patch("predictor.load_pipeline", side_effect=FileNotFoundError):
            app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
            self.assertFalse(app.exception)
            self.assertIn("missing", app.error[0].value)
        st.cache_resource.clear()


if __name__ == "__main__":
    unittest.main()
