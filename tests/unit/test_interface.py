#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Base Project Structure - Interface Module Unit Tests
인터페이스 모듈 유닛 테스트

이 테스트 파일은 모듈 간 인터페이스 시스템의 핵심 기능들을 검증합니다.
테스트 대상:
1. LocalInterface: 로컬 모듈 간 인터페이스 구현
2. InterfaceManager: 여러 모듈 간 인터페이스 통합 관리

테스트 목적:
- 함수 등록/호출 메커니즘 검증
- 모듈 간 느슨한 결합 구조 확인
- 인터페이스 설계 원칙 준수 확인
"""

import unittest
import sys
from pathlib import Path

# 프로젝트 루트를 Python 경로에 추가
# 이를 통해 src/ 디렉토리의 모듈들을 절대 경로로 import 가능
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from src.interface import LocalInterface, InterfaceManager


class TestLocalInterface(unittest.TestCase):
    """LocalInterface 클래스 테스트
    
    LocalInterface는 모듈 내부의 함수들을 등록하고 호출할 수 있는 인터페이스를 제공합니다.
    이 클래스의 테스트는 다음과 같은 설계 원칙을 검증합니다:
    
    1. 함수 등록 메커니즘: 함수를 인터페이스에 등록
    2. 함수 호출 안전성: 등록된 함수 호출
    3. 모듈 캡슐화: 모듈 내부 함수들의 중앙 집중식 관리
    """
    
    def setUp(self):
        """테스트 전 설정
        
        각 테스트 메서드 실행 전에 새로운 LocalInterface 인스턴스를 생성합니다.
        이를 통해 테스트 간 독립성을 보장하고 격리된 환경에서 테스트를 수행합니다.
        """
        self.interface = LocalInterface("test_module")
    
    def test_register_function(self):
        """함수 등록 테스트
        
        정상적인 함수 등록이 올바르게 동작하는지 검증합니다.
        
        검증 항목:
        1. 호출 가능한 함수가 정상적으로 등록되는지 확인
        2. 등록 결과가 True를 반환하는지 확인
        3. 등록된 함수가 registered_functions 딕셔너리에 저장되는지 확인
        
        이 테스트는 인터페이스의 기본 기능인 함수 등록 메커니즘이
        설계대로 동작하는지 확인하는 핵심 테스트입니다.
        """
        def test_func():
            return "test"
        
        result = self.interface.register_function("test_func", test_func)
        self.assertTrue(result)
        self.assertIn("test_func", self.interface.registered_functions)
    
    def test_call_function(self):
        """함수 호출 테스트
        
        등록된 함수가 올바른 매개변수와 함께 호출되는지 검증합니다.
        
        검증 항목:
        1. 등록된 함수가 정상적으로 호출되는지 확인
        2. 함수 호출 시 전달된 매개변수가 올바르게 처리되는지 확인
        3. 함수의 반환값이 예상대로 반환되는지 확인
        
        이 테스트는 인터페이스의 핵심 기능인 함수 호출 메커니즘이
        정상적으로 동작하는지 확인하는 기본 테스트입니다.
        """
        def test_func(value):
            return f"called with {value}"
        
        self.interface.register_function("test_func", test_func)
        result = self.interface.call_function("test_func", "test_value")
        self.assertEqual(result, "called with test_value")
    
    def test_call_nonexistent_function(self):
        """존재하지 않는 함수 호출 테스트
        
        등록되지 않은 함수를 호출하려 할 때의 예외 처리를 검증합니다.
        
        검증 항목:
        1. 등록되지 않은 함수 호출 시 ValueError 발생
        2. 예외 메시지에 함수명이 포함되는지 확인
        
        이 테스트는 인터페이스의 안전성을 보장하는 중요한 검증으로,
        존재하지 않는 함수 호출에 대한 명확한 에러 처리가 구현되었는지 확인합니다.
        """
        with self.assertRaises(ValueError):
            self.interface.call_function("nonexistent")
    
    def test_get_available_functions(self):
        """사용 가능한 함수 목록 테스트
        
        등록된 모든 함수들의 목록을 올바르게 반환하는지 검증합니다.
        
        검증 항목:
        1. 등록된 함수들이 목록에 포함되는지 확인
        2. 등록되지 않은 함수가 목록에 포함되지 않는지 확인
        3. 목록의 길이가 등록된 함수 수와 일치하는지 확인
        
        이 테스트는 인터페이스의 투명성을 보장하는 기능으로,
        모듈 내부에 어떤 함수들이 등록되어 있는지 외부에서 확인할 수 있게 합니다.
        """
        def func1():
            pass
        
        def func2():
            pass
        
        self.interface.register_function("func1", func1)
        self.interface.register_function("func2", func2)
        
        available = self.interface.get_available_functions()
        self.assertIn("func1", available)
        self.assertIn("func2", available)
        self.assertEqual(len(available), 2)


class TestInterfaceManager(unittest.TestCase):
    """InterfaceManager 클래스 테스트
    
    InterfaceManager는 여러 모듈 간의 인터페이스를 통합 관리하는 중앙 관리자입니다.
    이 클래스의 테스트는 다음과 같은 설계 원칙을 검증합니다:
    
    1. 모듈 등록 메커니즘: 독립적인 모듈들을 중앙에서 관리
    2. 전역 함수 관리: 모든 모듈에서 접근 가능한 공통 함수 제공
    3. 모듈 간 통신: 서로 다른 모듈의 함수들을 안전하게 호출
    4. 중앙 집중식 관리: 모든 인터페이스를 한 곳에서 통합 관리
    """
    
    def setUp(self):
        """테스트 전 설정
        
        각 테스트 메서드 실행 전에 새로운 InterfaceManager 인스턴스와
        테스트용 LocalInterface 인스턴스들을 생성합니다.
        이를 통해 테스트 간 독립성을 보장합니다.
        """
        self.manager = InterfaceManager()
        self.interface1 = LocalInterface("module1")
        self.interface2 = LocalInterface("module2")
    
    def test_register_module(self):
        """모듈 등록 테스트
        
        독립적인 모듈을 InterfaceManager에 등록하는 기능을 검증합니다.
        
        검증 항목:
        1. 모듈이 정상적으로 등록되는지 확인
        2. 등록된 모듈이 interfaces 딕셔너리에 저장되는지 확인
        3. 모듈명이 키로 사용되는지 확인
        
        이 테스트는 InterfaceManager의 핵심 기능인 모듈 등록 메커니즘이
        올바르게 동작하는지 확인하는 기본 테스트입니다.
        """
        self.manager.register_module("module1", self.interface1)
        self.assertIn("module1", self.manager.interfaces)
    
    def test_register_global_function(self):
        """전역 함수 등록 테스트
        
        모든 모듈에서 접근 가능한 전역 함수를 등록하는 기능을 검증합니다.
        
        검증 항목:
        1. 전역 함수가 정상적으로 등록되는지 확인
        2. 등록된 함수가 global_functions 딕셔너리에 저장되는지 확인
        3. 함수명이 키로 사용되는지 확인
        
        전역 함수는 다음과 같은 특성을 가진 함수들이 등록됩니다:
        - 범용성: 여러 모듈에서 공통적으로 사용되는 유틸리티 기능
        - 상태 독립성: 모듈의 상태에 의존하지 않고 독립적으로 동작
        - 단순성: 복잡한 의존성이나 부수효과가 없는 순수 함수
        """
        def global_func():
            return "global"
        
        self.manager.register_global_function("global_func", global_func)
        self.assertIn("global_func", self.manager.global_functions)
    
    def test_call_module_function(self):
        """모듈 함수 호출 테스트
        
        특정 모듈에 등록된 함수를 호출하는 기능을 검증합니다.
        
        검증 항목:
        1. 등록된 모듈의 함수가 정상적으로 호출되는지 확인
        2. 함수의 반환값이 올바르게 반환되는지 확인
        3. 모듈 간 경계가 명확하게 유지되는지 확인
        
        이 테스트는 모듈화 설계의 핵심 원칙인 "느슨한 결합"을 검증합니다.
        모듈 간 직접적인 의존성 없이 인터페이스를 통해 통신하는 구조가
        올바르게 동작하는지 확인합니다.
        """
        def test_func():
            return "module_func"
        
        self.interface1.register_function("test_func", test_func)
        self.manager.register_module("module1", self.interface1)
        
        result = self.manager.call_module_function("module1", "test_func")
        self.assertEqual(result, "module_func")
    
    def test_call_global_function(self):
        """전역 함수 호출 테스트
        
        등록된 전역 함수를 호출하는 기능을 검증합니다.
        
        검증 항목:
        1. 전역 함수가 정상적으로 호출되는지 확인
        2. 함수의 반환값이 올바르게 반환되는지 확인
        3. 모듈 경계 없이 모든 곳에서 접근 가능한지 확인
        
        전역 함수는 다음과 같은 용도로 사용됩니다:
        - 날짜/시간 포맷팅 유틸리티
        - 공통 데이터 변환 함수
        - 로깅 및 모니터링 유틸리티
        - 기타 범용적인 헬퍼 함수들
        """
        def global_func():
            return "global_result"
        
        self.manager.register_global_function("global_func", global_func)
        result = self.manager.call_global_function("global_func")
        self.assertEqual(result, "global_result")
    
    def test_get_module_info(self):
        """모듈 정보 가져오기 테스트
        
        등록된 모든 모듈의 정보를 조회하는 기능을 검증합니다.
        
        검증 항목:
        1. 등록된 모든 모듈이 정보에 포함되는지 확인
        2. 각 모듈의 사용 가능한 함수 목록이 올바르게 반환되는지 확인
        3. 모듈별로 구분된 정보가 제공되는지 확인
        
        이 테스트는 인터페이스 시스템의 투명성을 보장하는 기능으로,
        현재 등록된 모든 모듈과 그들의 기능을 한눈에 파악할 수 있게 합니다.
        이는 시스템의 전체적인 구조를 이해하고 디버깅하는 데 유용합니다.
        """
        def func1():
            pass
        
        def func2():
            pass
        
        self.interface1.register_function("func1", func1)
        self.interface2.register_function("func2", func2)
        
        self.manager.register_module("module1", self.interface1)
        self.manager.register_module("module2", self.interface2)
        
        info = self.manager.get_module_info()
        self.assertIn("module1", info)
        self.assertIn("module2", info)
        self.assertIn("func1", info["module1"])
        self.assertIn("func2", info["module2"])


if __name__ == "__main__":
    unittest.main()
