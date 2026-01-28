import unittest
from main import find_best_urinal


class TestFindBestUrinal(unittest.TestCase):
    """Test cases for best urinal finder"""
    
    def test_empty_string(self):
        """Empty input should return -1"""
        result = find_best_urinal("")
        self.assertEqual(result, -1)
    
    def test_single_empty_urinal(self):
        """Single empty urinal should return 0"""
        result = find_best_urinal("_")
        self.assertEqual(result, 0)
    
    def test_single_occupied_urinal(self):
        """Single occupied urinal should return -1"""
        result = find_best_urinal("x")
        self.assertEqual(result, -1)
    
    # all occupied
    def test_all_occupied_two(self):
        """Two occupied urinals - no spots available"""
        result = find_best_urinal("xx")
        self.assertEqual(result, -1)
    
    def test_all_occupied_three(self):
        """Three occupied - all full"""
        result = find_best_urinal("xxx")
        self.assertEqual(result, -1)
    
    # all empty
    def test_all_empty_three(self):
        """All empty - should pick a corner"""
        result = find_best_urinal("___")
        self.assertIn(result, [0, 2])
    
    # basic scenarios
    def test_one_occupied_at_start(self):
        """One person at start, pick furthest away"""
        result = find_best_urinal("x__")
        self.assertEqual(result, 2)
    
    def test_one_occupied_at_end(self):
        """One person at end, pick furthest away"""
        result = find_best_urinal("__x")
        self.assertEqual(result, 0)
    
    def test_two_occupied_at_ends(self):
        """People at ends - middle is best"""
        result = find_best_urinal("x___x")
        self.assertEqual(result, 2)
    
    def test_alternating_pattern(self):
        """Alternating people - pick empty gap"""
        result = find_best_urinal("x_x_x")
        self.assertIn(result, [1, 3])
    
    # handle different cases
    def test_uppercase_input(self):
        """Should handle uppercase X"""
        result = find_best_urinal("X_X")
        self.assertEqual(result, 1)
    
    def test_mixed_case(self):
        """Should handle mixed case input"""
        result = find_best_urinal("X__x")
        self.assertIn(result, [1, 2])


def run_tests_with_verbose():
    """Run all tests with verbose output"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    suite.addTests(loader.loadTestsFromTestCase(TestFindBestUrinal))
    
    runner = unittest.TextTestRunner(verbosity=2)
    return runner.run(suite)


if __name__ == '__main__':
    print("Running Urinal Finder Test Suite")
    print("=" * 70)
    
    result = run_tests_with_verbose()
    
    print("\n" + "=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.testsRun > 0:
        success_rate = ((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100)
        print(f"Success rate: {success_rate:.1f}%")
    
    if len(result.failures) == 0 and len(result.errors) == 0:
        print("\n All tests passed!")
    else:
        print("\n Some tests failed. Check output above.")