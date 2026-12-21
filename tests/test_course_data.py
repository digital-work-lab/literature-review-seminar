import unittest

from scripts.course_data import evaluation_badges, rating_average, semesters, total_participants


class CourseDataTest(unittest.TestCase):
    def test_rating_average_truncates_to_one_decimal(self):
        items = [{"evaluation_average": v} for v in (4.9, 5.0, 5.0)]
        self.assertEqual(rating_average(items), 4.9)

    def test_rating_average_keeps_exact_decimals(self):
        self.assertEqual(rating_average([{"evaluation_average": 4.6}]), 4.6)

    def test_semesters_are_complete_and_sorted(self):
        items = semesters()
        self.assertEqual([s["id"] for s in items], sorted(s["id"] for s in items))
        for item in items:
            self.assertGreater(item["participants"], 0)
            self.assertTrue(1 <= item["evaluation_average"] <= 5)

    def test_badges_use_course_yml(self):
        badges = evaluation_badges()
        self.assertIn(f"({rating_average(semesters())}%20/%205)", badges)
        self.assertIn(f"Enrollment-{total_participants(semesters())}%20students", badges)


if __name__ == "__main__":
    unittest.main()
