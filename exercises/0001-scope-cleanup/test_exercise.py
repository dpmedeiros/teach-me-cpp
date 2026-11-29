"""Check the learner's first-nonempty-line program; the unchanged starter should fail."""

from pathlib import Path
import subprocess
import tempfile
import unittest


class FirstNonemptyLineExerciseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary_directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temporary_directory.cleanup)
        cls.directory = Path(cls.temporary_directory.name)
        cls.binary = cls.directory / "exercise"
        source = Path(__file__).resolve().with_name("exercise.cpp")
        compilation = subprocess.run(
            ["g++", "-std=c++20", "-Wall", "-Wextra", "-Wpedantic", str(source), "-o", str(cls.binary)],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if compilation.returncode != 0:
            raise AssertionError(f"The exercise did not compile:\n{compilation.stdout}{compilation.stderr}")

    def run_exercise(self, *arguments):
        return subprocess.run(
            [str(self.binary), *map(str, arguments)], capture_output=True, text=True, timeout=5
        )

    def write_input(self, contents):
        pathname = self.directory / "input with spaces.txt"
        pathname.write_text(contents, encoding="utf-8")
        return pathname

    def test_given_a_nonempty_first_line_when_read_then_print_only_that_line(self):
        # Given
        pathname = self.write_input("first line\nsecond line\n")

        # When
        result = self.run_exercise(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (0, "first line\n"))

    def test_given_leading_empty_lines_when_read_then_print_the_first_nonempty_line(self):
        # Given
        pathname = self.write_input("\n\nfirst nonempty line\nnext line\n")

        # When
        result = self.run_exercise(pathname)

        # Then
        self.assertEqual(
            (result.returncode, result.stdout), (0, "first nonempty line\n"),
            "Skip every zero-character line and stop at the first nonempty line.",
        )

    def test_given_only_empty_lines_when_read_then_return_two_without_stdout(self):
        # Given
        pathname = self.write_input("\n\n\n")

        # When
        result = self.run_exercise(pathname)

        # Then
        self.assertEqual(
            (result.returncode, result.stdout), (2, ""),
            "Reaching the end without a nonempty line must return 2 and print nothing.",
        )

    def test_given_an_empty_file_when_read_then_return_two_without_stdout(self):
        # Given
        pathname = self.write_input("")

        # When
        result = self.run_exercise(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (2, ""))

    def test_given_a_spaces_only_line_when_read_then_treat_it_as_nonempty(self):
        # Given
        pathname = self.write_input("   \nnext line\n")

        # When
        result = self.run_exercise(pathname)

        # Then
        self.assertEqual(
            (result.returncode, result.stdout), (0, "   \n"),
            "A line containing spaces is nonempty; preserve those spaces.",
        )

    def test_given_spaces_around_text_when_read_then_preserve_every_space(self):
        # Given
        pathname = self.write_input("  first line  \nnext line\n")

        # When
        result = self.run_exercise(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (0, "  first line  \n"))

    def test_given_a_final_line_without_newline_when_read_then_print_it_with_a_newline(self):
        # Given
        pathname = self.write_input("last line")

        # When
        result = self.run_exercise(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (0, "last line\n"))

    def test_given_a_missing_file_when_opened_then_return_one_without_stdout(self):
        # Given
        pathname = self.directory / "missing.txt"

        # When
        result = self.run_exercise(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (1, ""))

    def test_given_no_pathname_when_invoked_then_return_64_without_stdout(self):
        # Given
        arguments = []

        # When
        result = self.run_exercise(*arguments)

        # Then
        self.assertEqual((result.returncode, result.stdout), (64, ""))

    def test_given_extra_pathnames_when_invoked_then_return_64_without_stdout(self):
        # Given
        pathname = self.write_input("first line\n")

        # When
        result = self.run_exercise(pathname, pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (64, ""))


if __name__ == "__main__":
    unittest.main()
