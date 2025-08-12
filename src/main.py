#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Base Project Structure - Main Entry Point
프로젝트의 메인 호출 함수
"""

import sys
import logging
from pathlib import Path

# 프로젝트 루트 디렉토리를 Python의 sys.path에 추가하여 프로젝트 내 모든 모듈을 import할 수 있도록 함
# 이를 통해 src/ 디렉토리의 모듈들을 절대 경로로 import 가능
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.interface import interface_manager, core_interface
from src.function1 import core_functions

# 로깅 설정 - 프로그램 실행 중 발생하는 이벤트와 오류를 추적하고 디버깅하기 위한 설정
# - level: 로그 레벨 설정 (DEBUG, INFO, WARNING, ERROR, CRITICAL)
# - format: 로그 메시지 형식 지정 (시간, 모듈명, 로그레벨, 메시지)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """메인 함수 - 프로젝트 실행의 시작점"""
    try:
        logger.info("Base Project Structure 시작")
        
        # 핵심 기능을 인터페이스에 등록
        # 1. 모듈 간 느슨한 결합: 직접 함수를 호출하지 않고 인터페이스를 통해 호출하여 모듈 간 의존성 감소
        # 2. 기능 확장성: 새로운 기능을 쉽게 추가/수정 가능
        # 3. 중앙 집중식 관리: 인터페이스 관리자를 통해 모든 기능을 한 곳에서 관리
        # 4. 에러 처리 일관성: 인터페이스에서 공통된 에러 처리 로직 제공
        core_interface.register_function("execute_main", core_functions.execute_main_function)
        core_interface.register_function("process_data", core_functions.process_data)
        core_interface.register_function("validate_result", core_functions.validate_result)
        
        # 인터페이스 관리자에 모듈 등록
        # 1.  core_interface를 interface_manager에 등록하여 다른 모듈에서 core의 기능을 호출할 수 있게 함
        # 2.  모듈 간 통신이 interface_manager를 통해 이루어져 결합도를 낮추고 유연성을 높임
        # 3.  core 모듈의 모든 registered_functions을 중앙에서 관리하고 접근 가능
        interface_manager.register_module("core", core_interface)
        
        # interface_manager를 통해 core 모듈의 execute_main 함수를 호출하여 핵심 기능을 실행
        # 1.  직접 core_functions.execute_main_function()을 호출하지 않고 인터페이스를 통해 호출
        # 2.  이를 통해 모듈 간 결합도를 낮추고 유지보수성과 테스트 용이성을 높임
        result = interface_manager.call_module_function("core", "execute_main")
        
        logger.info(f"프로젝트 실행 완료: {result}")
        return 0
        
    except Exception as e:
        logger.error(f"프로젝트 실행 중 오류 발생: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
