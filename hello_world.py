"""
Hello World - 첫 번째 테스트 파일
GitHub + Claude 협업 워크플로우 테스트용
"""

def greet(name: str) -> str:
      """인사말을 반환합니다."""
      return f"안녕하세요, {name}님! GitHub 레포가 정상 작동합니다."

if __name__ == "__main__":
      message = greet("AI")
      print(message)
