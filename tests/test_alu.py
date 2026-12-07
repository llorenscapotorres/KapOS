import subprocess
import unittest

from hdl_api import ALU8, ALUOp, Chip
from hdl_api.paths import BUILD_DIR, HARDWARE_DIR


def ensure_build() -> None:
    if not (BUILD_DIR / "ALU8.hdl").is_file():
        subprocess.run(["sh", str(HARDWARE_DIR / "build.sh")], check=True)


class ALU8Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        ensure_build()
        cls.alu = ALU8()

    def test_add(self) -> None:
        result = self.alu.execute(ALUOp.ADD, 3, 5)
        self.assertEqual(result.out, 8)
        self.assertFalse(result.ov)
        self.assertFalse(result.cout)
        self.assertFalse(result.zr)
        self.assertFalse(result.ng)

    def test_add_signed_overflow(self) -> None:
        result = self.alu.execute(ALUOp.ADD, 127, 1)
        self.assertEqual(result.out, 128)
        self.assertTrue(result.ov)
        self.assertFalse(result.cout)
        self.assertTrue(result.ng)

    def test_add_unsigned_carry(self) -> None:
        result = self.alu.execute(ALUOp.ADD, 255, 1)
        self.assertEqual(result.out, 0)
        self.assertFalse(result.ov)
        self.assertTrue(result.cout)
        self.assertTrue(result.zr)

    def test_add_overflow_and_carry(self) -> None:
        result = self.alu.execute(ALUOp.ADD, 128, 128)
        self.assertEqual(result.out, 0)
        self.assertTrue(result.ov)
        self.assertTrue(result.cout)
        self.assertTrue(result.zr)

    def test_sub(self) -> None:
        result = self.alu.execute(ALUOp.SUB, 10, 3)
        self.assertEqual(result.out, 7)
        self.assertFalse(result.ov)
        self.assertTrue(result.cout)
        self.assertFalse(result.zr)
        self.assertFalse(result.ng)

    def test_sub_to_zero(self) -> None:
        result = self.alu.execute(ALUOp.SUB, 5, 5)
        self.assertEqual(result.out, 0)
        self.assertTrue(result.zr)
        self.assertFalse(result.ng)

    def test_and(self) -> None:
        result = self.alu.execute(ALUOp.AND, 0xCC, 0xAA)
        self.assertEqual(result.out, 0x88)
        self.assertFalse(result.ov)
        self.assertFalse(result.cout)
        self.assertFalse(result.zr)
        self.assertTrue(result.ng)

    def test_or(self) -> None:
        result = self.alu.execute(ALUOp.OR, 0xCC, 0xAA)
        self.assertEqual(result.out, 0xEE)
        self.assertTrue(result.ng)

    def test_xor(self) -> None:
        result = self.alu.execute(ALUOp.XOR, 0xCC, 0xAA)
        self.assertEqual(result.out, 0x66)
        self.assertFalse(result.ng)

    def test_not(self) -> None:
        result = self.alu.execute(ALUOp.NOT, 0xCC, 0xFF)
        self.assertEqual(result.out, 0x33)

    def test_run_many(self) -> None:
        values = self.alu.run_many(
            [
                {"x": 1, "y": 2, "op": ALUOp.ADD},
                {"x": 3, "y": 4, "op": ALUOp.ADD},
            ]
        )
        self.assertEqual([row["out"] for row in values], [3, 7])


class GenericChipTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        ensure_build()

    def test_and_chip(self) -> None:
        chip = Chip(BUILD_DIR / "And.hdl")
        self.assertEqual(chip.run(a=1, b=0), {"out": False})
        self.assertEqual(chip.run(a=1, b=1), {"out": True})

    def test_pin_named_in(self) -> None:
        chip = Chip(BUILD_DIR / "Not.hdl")
        self.assertEqual(chip.run_values({"in": 0}), {"out": True})


if __name__ == "__main__":
    unittest.main()
