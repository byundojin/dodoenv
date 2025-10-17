import unittest
from dodoenv import Exceptions


class TestEnvNotFoundException(unittest.TestCase):
    """EnvNotFoundException 예외 클래스 테스트"""

    def test_exception_creation(self):
        """예외 객체 생성"""
        exc = Exceptions.EnvNotFoundException('TEST_VAR')
        self.assertIsInstance(exc, Exception)
        self.assertEqual(exc.env_name, 'TEST_VAR')

    def test_exception_can_be_raised(self):
        """예외가 정상적으로 발생하는지 확인"""
        Exp = Exceptions.EnvNotFoundException
        with self.assertRaises(Exp):
            raise Exp('TEST_MISSING_VAR')


    def test_exception_message_format(self):
        """예외 메시지 형식 검증"""
        Exp = Exceptions.EnvNotFoundException
        try:
            raise Exp('MY_ENV_VAR')
        except Exp as e:
            expected_message = "EnvNotFound Exception : MY_ENV_VAR is not found."
            self.assertEqual(str(e), expected_message)

if __name__ == '__main__':
    unittest.main()