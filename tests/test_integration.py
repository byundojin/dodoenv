import unittest
import os
from dodoenv import Env


class TestIntegrationRealWorldScenarios(unittest.TestCase):
    """실제 사용 시나리오 통합 테스트"""

    def setUp(self):
        """각 테스트 전 환경변수 초기화"""
        for key in list(os.environ.keys()):
            if key.startswith('TEST_') or key.startswith('DATABASE_') or key.startswith('API_'):
                del os.environ[key]

    def tearDown(self):
        """각 테스트 후 환경변수 정리"""
        for key in list(os.environ.keys()):
            if key.startswith('TEST_') or key.startswith('DATABASE_') or key.startswith('API_'):
                del os.environ[key]

    def test_readme_example(self):
        """README에 있는 예제 시나리오"""
        os.environ['EXAMPLE_VALUE'] = 'hello'
        os.environ['EXAMPLE_INT_VALUE'] = '42'

        class Config:
            EXAMPLE_VALUE = Env[str]()
            EXAMPLE_INT_VALUE = Env[int](func=int)
            EXAMPLE_DEFAULT_VALUE = Env[str](default="default_value")

        self.assertEqual(Config.EXAMPLE_VALUE, 'hello')
        self.assertEqual(Config.EXAMPLE_INT_VALUE, 42)
        self.assertEqual(Config.EXAMPLE_DEFAULT_VALUE, 'default_value')

    def test_database_configuration(self):
        """데이터베이스 설정 시나리오"""
        os.environ['DATABASE_HOST'] = 'localhost'
        os.environ['DATABASE_PORT'] = '5432'
        os.environ['DATABASE_NAME'] = 'mydb'
        os.environ['DATABASE_USER'] = 'admin'
        os.environ['DATABASE_PASSWORD'] = 'secret123'

        class DatabaseConfig:
            DATABASE_HOST = Env[str]()
            DATABASE_PORT = Env[int](func=int)
            DATABASE_NAME = Env[str]()
            DATABASE_USER = Env[str]()
            DATABASE_PASSWORD = Env[str]()
            DATABASE_SSL = Env[bool](default=False)

        self.assertEqual(DatabaseConfig.DATABASE_HOST, 'localhost')
        self.assertEqual(DatabaseConfig.DATABASE_PORT, 5432)
        self.assertEqual(DatabaseConfig.DATABASE_NAME, 'mydb')
        self.assertEqual(DatabaseConfig.DATABASE_USER, 'admin')
        self.assertEqual(DatabaseConfig.DATABASE_PASSWORD, 'secret123')
        self.assertEqual(DatabaseConfig.DATABASE_SSL, False)

    def test_api_configuration_with_timeout(self):
        """API 설정 시나리오"""
        os.environ['API_KEY'] = 'sk-1234567890abcdef'
        os.environ['API_TIMEOUT'] = '30'
        os.environ['API_MAX_RETRIES'] = '3'

        class ApiConfig:
            API_KEY = Env[str]()
            API_TIMEOUT = Env[int](func=int)
            API_MAX_RETRIES = Env[int](func=int)
            API_BASE_URL = Env[str](default='https://api.example.com')

        self.assertEqual(ApiConfig.API_KEY, 'sk-1234567890abcdef')
        self.assertEqual(ApiConfig.API_TIMEOUT, 30)
        self.assertEqual(ApiConfig.API_MAX_RETRIES, 3)
        self.assertEqual(ApiConfig.API_BASE_URL, 'https://api.example.com')

    def test_feature_flags_with_custom_converter(self):
        """기능 플래그 설정 시나리오"""
        os.environ['FEATURE_DARK_MODE'] = 'true'
        os.environ['FEATURE_BETA_UI'] = 'false'
        os.environ['FEATURE_ANALYTICS'] = '1'

        def str_to_bool(s: str) -> bool:
            return s.lower() in ('true', '1', 'yes', 'on')

        class FeatureFlags:
            FEATURE_DARK_MODE = Env[bool](func=str_to_bool)
            FEATURE_BETA_UI = Env[bool](func=str_to_bool)
            FEATURE_ANALYTICS = Env[bool](func=str_to_bool)
            FEATURE_EXPERIMENTAL = Env[bool](default=False)

        self.assertTrue(FeatureFlags.FEATURE_DARK_MODE)
        self.assertFalse(FeatureFlags.FEATURE_BETA_UI)
        self.assertTrue(FeatureFlags.FEATURE_ANALYTICS)
        self.assertFalse(FeatureFlags.FEATURE_EXPERIMENTAL)

    def test_comma_separated_list_parsing(self):
        """쉼표로 구분된 리스트 파싱"""
        os.environ['ALLOWED_HOSTS'] = 'localhost,127.0.0.1,example.com'
        os.environ['CORS_ORIGINS'] = 'http://localhost:3000,https://example.com'

        def parse_csv(s: str) -> list:
            return [item.strip() for item in s.split(',')]

        class Config:
            ALLOWED_HOSTS = Env[list](func=parse_csv)
            CORS_ORIGINS = Env[list](func=parse_csv)

        self.assertEqual(Config.ALLOWED_HOSTS, ['localhost', '127.0.0.1', 'example.com'])
        self.assertEqual(Config.CORS_ORIGINS, ['http://localhost:3000', 'https://example.com'])

    def test_mixed_required_and_optional_config(self):
        """필수 및 선택적 설정이 혼합된 경우"""
        os.environ['APP_NAME'] = 'MyApp'
        os.environ['APP_VERSION'] = '1.0.0'

        class AppConfig:
            APP_NAME = Env[str]()  # 필수
            APP_VERSION = Env[str]()  # 필수
            APP_ENV = Env[str](default='development')  # 선택
            APP_DEBUG = Env[bool](default=True)  # 선택
            APP_PORT = Env[int](default=8000)  # 선택

        self.assertEqual(AppConfig.APP_NAME, 'MyApp')
        self.assertEqual(AppConfig.APP_VERSION, '1.0.0')
        self.assertEqual(AppConfig.APP_ENV, 'development')
        self.assertEqual(AppConfig.APP_DEBUG, True)
        self.assertEqual(AppConfig.APP_PORT, 8000)

    def test_json_config_parsing(self):
        """JSON 형식 설정 파싱"""
        os.environ['CONFIG_JSON'] = '{"key": "value", "number": 42}'

        import json

        class Config:
            CONFIG_JSON = Env[dict](func=json.loads)

        self.assertEqual(Config.CONFIG_JSON, {"key": "value", "number": 42})
        self.assertIsInstance(Config.CONFIG_JSON, dict)

    def test_url_parsing(self):
        """URL 파싱 시나리오"""
        os.environ['DATABASE_URL'] = 'postgresql://user:pass@localhost:5432/dbname'

        def parse_database_url(url: str) -> dict:
            # 간단한 파싱 예제
            return {'url': url, 'parsed': True}

        class Config:
            DATABASE_URL = Env[dict](func=parse_database_url)

        result = Config.DATABASE_URL
        self.assertEqual(result['url'], 'postgresql://user:pass@localhost:5432/dbname')
        self.assertTrue(result['parsed'])

    def test_numeric_with_default_zero(self):
        """숫자형 기본값 0 시나리오"""
        class Config:
            MAX_CONNECTIONS = Env[int](default=0)
            TIMEOUT_SECONDS = Env[float](default=0.0)

        self.assertEqual(Config.MAX_CONNECTIONS, 0)
        self.assertEqual(Config.TIMEOUT_SECONDS, 0.0)

    def test_multiple_config_classes(self):
        """여러 설정 클래스 사용"""
        os.environ['DB_HOST'] = 'db.example.com'
        os.environ['CACHE_HOST'] = 'cache.example.com'

        class DatabaseConfig:
            DB_HOST = Env[str]()

        class CacheConfig:
            CACHE_HOST = Env[str]()

        self.assertEqual(DatabaseConfig.DB_HOST, 'db.example.com')
        self.assertEqual(CacheConfig.CACHE_HOST, 'cache.example.com')


class TestEdgeCasesAndErrorHandling(unittest.TestCase):
    """엣지 케이스 및 에러 처리 테스트"""

    def setUp(self):
        for key in list(os.environ.keys()):
            if key.startswith('TEST_'):
                del os.environ[key]

    def tearDown(self):
        for key in list(os.environ.keys()):
            if key.startswith('TEST_'):
                del os.environ[key]

    def test_special_characters_in_value(self):
        """특수 문자가 포함된 값"""
        os.environ['TEST_SPECIAL'] = '!@#$%^&*()_+-=[]{}|;:,.<>?'

        class Config:
            TEST_SPECIAL = Env[str]()

        self.assertEqual(Config.TEST_SPECIAL, '!@#$%^&*()_+-=[]{}|;:,.<>?')

    def test_unicode_characters(self):
        """유니코드 문자 처리"""
        os.environ['TEST_UNICODE'] = '한글テスト中文🎉'

        class Config:
            TEST_UNICODE = Env[str]()

        self.assertEqual(Config.TEST_UNICODE, '한글テスト中文🎉')

    def test_very_long_value(self):
        """매우 긴 값"""
        long_value = 'a' * 10000
        os.environ['TEST_LONG'] = long_value

        class Config:
            TEST_LONG = Env[str]()

        self.assertEqual(Config.TEST_LONG, long_value)
        self.assertEqual(len(Config.TEST_LONG), 10000)

    def test_newline_in_value(self):
        """값에 개행 문자 포함"""
        os.environ['TEST_MULTILINE'] = 'line1\nline2\nline3'

        class Config:
            TEST_MULTILINE = Env[str]()

        self.assertIn('\n', Config.TEST_MULTILINE)
        self.assertEqual(Config.TEST_MULTILINE.count('\n'), 2)

    def test_conversion_with_whitespace(self):
        """공백이 포함된 값의 타입 변환"""
        os.environ['TEST_INT_WITH_SPACE'] = '  42  '

        def int_strip(s: str) -> int:
            return int(s.strip())

        class Config:
            TEST_INT_WITH_SPACE = Env[int](func=int_strip)

        self.assertEqual(Config.TEST_INT_WITH_SPACE, 42)


if __name__ == '__main__':
    unittest.main()