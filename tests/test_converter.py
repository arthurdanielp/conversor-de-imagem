import tempfile
import unittest
from pathlib import Path
from PIL import Image
from converter import convert, main


class ConverterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / 'sample.png'
        Image.new('RGBA', (8, 8), (255, 0, 0, 0)).save(self.source)

    def test_formats(self):
        for target, expected in [('png', 'PNG'), ('jpg', 'JPEG'), ('webp', 'WEBP')]:
            with self.subTest(target=target):
                dest = self.root / f'out.{target}'
                convert(self.source, dest, target)
                with Image.open(dest) as image:
                    self.assertEqual(image.format, expected)
                    self.assertEqual(image.size, (8, 8))
                    if target == 'jpg':
                        self.assertEqual(image.getpixel((0, 0)), (255, 255, 255))
                    else:
                        self.assertEqual(image.convert('RGBA').getpixel((0, 0))[3], 0)

    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):
            convert(self.source, self.source, 'png')
        self.assertTrue(self.source.exists())

    def test_invalid_image(self):
        bad = self.root / 'bad.png'
        bad.write_text('invalid')
        with self.assertRaises(OSError):
            convert(bad, self.root / 'out.jpg', 'jpg')

    def test_batch(self):
        Image.new('RGB', (4, 4)).save(self.root / 'other.jpg')
        output = self.root / 'output'
        self.assertEqual(main([str(self.root), str(output), '--formato', 'webp']), 0)
        self.assertEqual(len(list(output.glob('*.webp'))), 2)

    def test_invalid_directory(self):
        self.assertEqual(main([str(self.root / 'missing'), str(self.root / 'out'), '--formato', 'png']), 1)

    def test_same_directory(self):
        self.assertEqual(main([str(self.root), str(self.root), '--formato', 'png']), 1)


if __name__ == '__main__':
    unittest.main()
