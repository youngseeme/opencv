import os
import cv2

# Conda 환경의 최상위 폴더 경로
base_search_path = r'/opt/anaconda3/envs/cv_env' 
target_file = 'haarcascade_frontalcatface.xml'
found_path = None

print(f"[{base_search_path}] 내에서 {target_file} 검색 시작...")

for root, dirs, files in os.walk(base_search_path):
    if target_file in files:
        found_path = os.path.join(root, target_file)
        break

if found_path:
    print(f"\n✅ 파일을 찾았습니다: {found_path}")
    
    # 찾은 경로로 분류기 로드 시도
    face_cascade = cv2.CascadeClassifier(found_path)
    if not face_cascade.empty():
        print("분류기 로드 성공! 이제 이 경로를 사용하시면 됩니다.")
    else:
        print("분류기 로드 실패: 파일은 찾았지만 내용에 문제가 있을 수 있습니다.")
else:
    print("\n❌ 파일을 찾지 못했습니다. 설치 문제일 수 있습니다.")