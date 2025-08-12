#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Base Project Structure - Core Functions Module Unit Tests
핵심 기능 모듈 유닛 테스트

이 테스트 파일은 CoreFunctions 클래스의 핵심 기능들을 검증합니다.
테스트 대상:
1. 데이터 처리 기능 (process_data)

테스트 목적:
- 데이터 처리 로직의 정확성 검증
- 핵심 기능의 정상 동작 보장
"""

import unittest
import sys
from pathlib import Path

# 프로젝트 루트를 Python 경로에 추가
# 이를 통해 src/ 디렉토리의 모듈들을 절대 경로로 import 가능
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from src.function1 import CoreFunctions


class TestCoreFunctions(unittest.TestCase):
    """CoreFunctions 클래스 테스트
    
    CoreFunctions는 프로젝트의 핵심 기능을 담당하는 클래스입니다.
    이 클래스의 테스트는 다음과 같은 설계 원칙을 검증합니다:
    
    1. 데이터 처리 정확성: 입력 데이터를 올바르게 처리하고 변환
    2. 결과 구조 검증: 처리된 결과가 예상된 형식과 값을 가지는지 확인
    """
    
    def setUp(self):
        """테스트 전 설정
        
        각 테스트 메서드 실행 전에 새로운 CoreFunctions 인스턴스를 생성합니다.
        이를 통해 테스트 간 독립성을 보장하고 격리된 환경에서 테스트를 수행합니다.
        
        CoreFunctions 인스턴스는 다음과 같은 초기 상태를 가집니다:
        - config: 빈 딕셔너리 (설정 정보 저장용)
        - data_cache: 빈 딕셔너리 (캐시 데이터 저장용)
        """
        self.core_funcs = CoreFunctions()
    
    def test_process_data(self):
        """데이터 처리 기능 테스트
        
        CoreFunctions의 핵심 기능인 데이터 처리 로직을 검증합니다.
        
        검증 항목:
        1. 반환값이 딕셔너리 형태인지 확인
        2. 필수 필드들(total_count, sum, average, metadata)이 포함되는지 확인
        3. 계산된 값들이 예상 결과와 일치하는지 확인
        4. 메타데이터가 올바르게 포함되는지 확인
        
        이 테스트는 데이터 처리 파이프라인의 핵심 단계를 검증합니다:
        - 입력 데이터 수집 (sample_data)
        - 데이터 변환 및 계산 (total_count, sum, average)
        - 메타데이터 추가 (source, processed_at)
        - 결과 구조화 및 반환
        
        예상되는 처리 결과:
        - total_count: 5 (items 리스트의 길이)
        - sum: 15 (items 리스트의 합계)
        - average: 3.0 (items 리스트의 평균)
        - metadata: 원본 메타데이터 유지
        """
        result = self.core_funcs.process_data()
        
        # 결과가 딕셔너리인지 확인
        self.assertIsInstance(result, dict)
        
        # 필수 필드들이 있는지 확인
        self.assertIn("total_count", result)
        self.assertIn("sum", result)
        self.assertIn("average", result)
        self.assertIn("metadata", result)
        
        # 값 검증
        self.assertEqual(result["total_count"], 5)
        self.assertEqual(result["sum"], 15)
        self.assertEqual(result["average"], 3.0)
    
if __name__ == "__main__":
    unittest.main()
