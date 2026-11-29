"""Check the first-line reference example without leaving a compiled binary behind."""

from pathlib import Path
import subprocess
import tempfile
import unittest


class FirstLineExampleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary_directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temporary_directory.cleanup)
        cls.directory = Path(cls.temporary_directory.name)
        cls.binary = cls.directory / "first_line"
        source = Path(__file__).resolve().parents[1] / "exercises/0001-scope-cleanup/first_line.cpp"
        compilation = subprocess.run(
            ["g++", "-std=c++20", "-Wall", "-Wextra", "-Wpedantic", str(source), "-o", str(cls.binary)],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if compilation.returncode != 0:
            raise AssertionError(f"The reference example did not compile:\n{compilation.stdout}{compilation.stderr}")

    def run_example(self, *arguments):
        return subprocess.run(
            [str(self.binary), *map(str, arguments)], capture_output=True, text=True, timeout=5
        )

    def write_input(self, contents):
        pathname = self.directory / "input with spaces.txt"
        pathname.write_text(contents, encoding="utf-8")
        return pathname

    def test_given_two_lines_when_read_then_print_only_the_first_line(self):
        # Given
        pathname = self.write_input("first line\nsecond line\n")

        # When
        result = self.run_example(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (0, "first line\n"))

    def test_given_no_final_newline_when_read_then_print_the_line_with_a_newline(self):
        # Given
        pathname = self.write_input("last line")

        # When
        result = self.run_example(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (0, "last line\n"))

    def test_given_a_blank_first_line_when_read_then_print_a_blank_line_successfully(self):
        # Given
        pathname = self.write_input("\nsecond line\n")

        # When
        result = self.run_example(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (0, "\n"))

    def test_given_spaces_in_the_first_line_when_read_then_preserve_every_space(self):
        # Given
        pathname = self.write_input("  first line  \nsecond line\n")

        # When
        result = self.run_example(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (0, "  first line  \n"))

    def test_given_an_empty_file_when_read_then_return_two_without_stdout(self):
        # Given
        pathname = self.write_input("")

        # When
        result = self.run_example(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (2, ""))

    def test_given_a_missing_file_when_opened_then_return_one_without_stdout(self):
        # Given
        pathname = self.directory / "missing.txt"

        # When
        result = self.run_example(pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (1, ""))

    def test_given_no_pathname_when_invoked_then_return_64_without_stdout(self):
        # Given
        arguments = []

        # When
        result = self.run_example(*arguments)

        # Then
        self.assertEqual((result.returncode, result.stdout), (64, ""))

    def test_given_extra_pathnames_when_invoked_then_return_64_without_stdout(self):
        # Given
        pathname = self.write_input("first line\n")

        # When
        result = self.run_example(pathname, pathname)

        # Then
        self.assertEqual((result.returncode, result.stdout), (64, ""))


if __name__ == "__main__":
    unittest.main()
