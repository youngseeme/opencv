import cv2
import os
import shutil

# 입력, 출력 폴더 설정

def removeNoiz(foldername="daisy",train="train"):
input_folder = "./data/flowers_/"+train
output_folder = "./data/flowers2/"+train

in_path = os.path.join(input_folder, foldername)
out_path = os.path.join(output_folder, foldername)
if os.path.exists(out_path):
    shutil.rmtree(out_path)

os.makedirs(out_path, exist_ok=True)

# 폴더 내 모든 파일 반복
print(os.listdir(in_path))
for filename in os.listdir(in_path):
    print(filename)
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
        img_path = os.path.join(in_path, filename)
        img = cv2.imread(img_path)

        # 노이즈 제거 (가우시안 블러)
        denoised = cv2.GaussianBlur(img, (5, 5), 0)

        #denoised = cv2.bilateralFilter(img, 9, 75, 75)
        # 결과 저장
        output_path = os.path.join(out_path, filename)
        cv2.imwrite(output_path, denoised)

        print(f"Processed: {filename}")

removeNoiz("daisy")
removeNoiz("dandelion")
removeNoiz("rose")
removeNoiz("sunflower")
removeNoiz("tulip")

removeNoiz("daisy", "test")
removeNoiz("dandelion", "test")
removeNoiz("rose", "test")
removeNoiz("sunflower", "test")
removeNoiz("tulip", "test")