import unittest
import os
from dodoenv import Env, load_dotenv

load_dotenv("tests/.test.env")

class Config:
    EXAMPLE_VALUE = Env[str]()
    EXAMPLE_INT_VALUE = Env[int](func=int)
    EXAMPLE_DEFAULT_VALUE = Env[str](default="default_value")
    EXAMPLE_NOT_DEFAULT_VALUE = Env[str](default="default_value")
    
class TestEnvBasicFunctionality(unittest.TestCase):
    """Env 클래스 기본 동작 테스트"""

    def test_example_value_string_from_env(self):
        """환경변수에서 문자열 로드"""
        self.assertEqual(Config.EXAMPLE_VALUE, "test_string")
        self.assertIsInstance(Config.EXAMPLE_VALUE, str)

    def test_example_int_value_with_type_conversion(self):
        """func를 사용한 정수 타입 변환"""
        self.assertEqual(Config.EXAMPLE_INT_VALUE, 42)
        self.assertIsInstance(Config.EXAMPLE_INT_VALUE, int)

    def test_example_default_value_uses_default(self):
        """환경변수 미존재 시 기본값 사용"""
        self.assertEqual(Config.EXAMPLE_DEFAULT_VALUE, "default_value")

    def test_example_not_default_value_prefers_env(self):
        """환경변수 값이 기본값보다 우선"""
        self.assertEqual(Config.EXAMPLE_NOT_DEFAULT_VALUE, "not_default")


if __name__ == '__main__':
    unittest.main()