from .test_env import TestEnvBasicFunctionality
from .test_exception import TestEnvNotFoundException
from .test_integration import (
    TestEdgeCasesAndErrorHandling,
    TestIntegrationRealWorldScenarios
)

if __name__ == '__main__':
    from unittest import main
    main()