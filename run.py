#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Base Project Structure - 실행 스크립트
"""

import sys
from pathlib import Path

# 프로젝트 루트를 Python 경로에 추가
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

if __name__ == "__main__":
    try:
        from src.main import main
        sys.exit(main())
    except ImportError as e:
        print(f"모듈 import 실패: {e}")
        print("src 폴더와 필요한 파일들이 올바르게 생성되었는지 확인하세요.")
        sys.exit(1)
    except Exception as e:
        print(f"실행 중 오류 발생: {e}")
        sys.exit(1)
