#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Base Project Structure - Interface Module
로컬 프로젝트 간 인터페이스 정의
"""

import logging
from typing import Dict, Any, List, Optional, Callable
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)


class ModuleInterface(ABC):
    """모듈 간 인터페이스 기본 클래스"""
    
    def __init__(self, module_name: str):
        self.module_name = module_name
        self.registered_functions = {}
        self.data_handlers = {}
        
    @abstractmethod
    def register_function(self, name: str, func: Callable) -> bool:
        """함수를 인터페이스에 등록"""
        pass
    
    @abstractmethod
    def call_function(self, name: str, *args, **kwargs) -> Any:
        """등록된 함수 호출"""
        pass
    
    def get_available_functions(self) -> List[str]:
        """사용 가능한 함수 목록 반환"""
        return list(self.registered_functions.keys())


class LocalInterface(ModuleInterface):
    """로컬 모듈 간 인터페이스 구현"""
    
    def register_function(self, name: str, func: Callable) -> bool:
        """함수를 인터페이스에 등록"""
        try:
            if not callable(func):
                raise ValueError(f"{name}은 호출 가능한 함수가 아닙니다")
            
            self.registered_functions[name] = func
            logger.info(f"함수 등록 완료: {name} in {self.module_name}")
            return True
            
        except Exception as e:
            logger.error(f"함수 등록 실패: {name} - {e}")
            return False
    
    def call_function(self, name: str, *args, **kwargs) -> Any:
        """등록된 함수 호출"""
        try:
            if name not in self.registered_functions:
                raise ValueError(f"등록되지 않은 함수: {name}")
            
            func = self.registered_functions[name]
            logger.info(f"함수 호출: {name} in {self.module_name}")
            result = func(*args, **kwargs)
            
            return result
            
        except Exception as e:
            logger.error(f"함수 호출 실패: {name} - {e}")
            raise
    
    def register_data_handler(self, data_type: str, handler: Callable):
        """데이터 타입별 핸들러 등록
        
        Args:
            data_type (str): 등록할 데이터 타입 (예: "json_type1", "json_type2" 등)
            handler (Callable): 해당 데이터 타입을 처리할 핸들러 함수
            
        같은 데이터 형식이라도 기능별로 다른 처리가 필요할 때 사용됩니다.
        예를 들어 JSON 데이터를 처리하는 두 기능이 있을 때:
        
        1. execute_main 함수:
           - json_type1: 사용자 정보 JSON 파일 처리
           - 필요한 필드: id, name, role만 추출
           >>> interface.register_data_handler("json_type1", parse_user_json)
           
        2. process_data 함수: 
           - json_type2: 거래 데이터 JSON 파일 처리
           - 모든 필드 유지하고 금액 필드만 숫자로 변환
           >>> interface.register_data_handler("json_type2", parse_transaction_json)
        
        이렇게 같은 JSON 형식이라도 기능에 따라 
        데이터 타입을 구분하여 각각 다른 처리 로직을 적용할 수 있습니다.
        
        >>> result1 = interface.process_data("json_type1", user_data)
        >>> result2 = interface.process_data("json_type2", transaction_data)
        """
        self.data_handlers[data_type] = handler
        logger.info(f"데이터 핸들러 등록: {data_type}")
    
    def process_data(self, data_type: str, data: Any) -> Any:
        """데이터 타입별 처리
        
        Args:
            data_type (str): 처리할 데이터의 타입 (예: "json_type1", "json_type2" 등)
            data (Any): 처리할 데이터
            
        Returns:
            Any: 처리된 데이터
            
        등록된 데이터 핸들러를 사용하여 데이터를 처리합니다.
        데이터 타입별로 다른 처리가 필요할 때 사용됩니다.
        
        예시:
        >>> # 사용자 정보 JSON 처리 (id, name, role만 추출)
        >>> result1 = interface.process_data("json_type1", user_data)
        
        >>> # 거래 데이터 JSON 처리 (금액 필드만 숫자로 변환)
        >>> result2 = interface.process_data("json_type2", transaction_data)
        
        등록된 핸들러가 없는 경우 원본 데이터를 그대로 반환합니다.
        """
        if data_type in self.data_handlers:
            return self.data_handlers[data_type](data)
        else:
            logger.warning(f"등록되지 않은 데이터 타입: {data_type}")
            return data


class InterfaceManager:
    """인터페이스 관리자 - 여러 모듈 간 인터페이스 통합 관리"""
    
    def __init__(self):
        self.interfaces = {}
        self.global_functions = {}
        
    def register_module(self, module_name: str, interface: LocalInterface):
        """모듈 인터페이스 등록
        
        Args:
            module_name (str): 등록할 모듈의 이름
            interface (LocalInterface): 등록할 모듈의 인터페이스 객체
            
        모듈로 등록하기 위한 특성:
        1. 독립적인 기능 단위: 모듈은 특정 도메인/기능에 대해 응집도 높은 기능들의 집합
        2. 명확한 인터페이스: 외부와의 상호작용이 잘 정의된 인터페이스를 통해 이루어짐
        3. 재사용 가능성: 다른 부분에서도 활용될 수 있는 공통 기능
        4. 확장성: 새로운 기능을 쉽게 추가할 수 있는 구조
        """
        self.interfaces[module_name] = interface
        logger.info(f"모듈 인터페이스 등록: {module_name}")
    
    def register_global_function(self, name: str, func: Callable):
        """전역 함수 등록 - 모든 모듈에서 접근 가능
        
        전역 함수로 등록하면 좋은 특성:
        1. 범용성: 여러 모듈에서 공통적으로 사용되는 유틸리티 기능
        2. 상태 독립성: 모듈의 상태에 의존하지 않고 독립적으로 동작
        3. 단순성: 복잡한 의존성이나 부수효과가 없는 순수 함수
        4. 안정성: 자주 변경되지 않고 안정적인 인터페이스 제공
        5. 성능: 여러 곳에서 재사용되어 코드 중복을 방지하고 성능 최적화 가능

        예시:
        >>> # 날짜/시간 포맷팅 유틸리티 함수 등록
        >>> interface_manager.register_global_function("format_datetime", format_datetime)
        >>> # 모든 모듈에서 사용 가능
        >>> formatted = interface_manager.call_global_function("format_datetime", datetime.now())
        """
        self.global_functions[name] = func
        logger.info(f"전역 함수 등록: {name}")
    
    def call_module_function(self, module_name: str, func_name: str, *args, **kwargs) -> Any:
        """특정 모듈의 함수 호출"""
        if module_name not in self.interfaces:
            raise ValueError(f"등록되지 않은 모듈: {module_name}")
        
        return self.interfaces[module_name].call_function(func_name, *args, **kwargs)
    
    def call_global_function(self, name: str, *args, **kwargs) -> Any:
        """전역 함수 호출"""
        if name not in self.global_functions:
            raise ValueError(f"등록되지 않은 전역 함수: {name}")
        
        return self.global_functions[name](*args, **kwargs)
    
    def get_module_info(self) -> Dict[str, List[str]]:
        """모듈별 사용 가능한 함수 정보 반환"""
        return {
            module_name: interface.get_available_functions()
            for module_name, interface in self.interfaces.items()
        }


# 기본 인터페이스 인스턴스들
core_interface = LocalInterface("core")

# 인터페이스 관리자
interface_manager = InterfaceManager()
