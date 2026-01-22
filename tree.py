import cv2
import numpy as np
import random

# 색상
bg_color = (140, 180, 210)
tree_color = (34, 91, 41) 
bauble_color1 = (182, 207, 182)
bauble_color2 = (195, 215, 254)
topper_color = (81, 237, 255)
garland_color = (181, 255, 255)
snow_color = (224, 233, 239)
text_color = (110, 119, 204)

# ==================================
# 1. 500x500 크기의 검은색 배경 이미지 생성
# 3채널 (컬러), 픽셀 값 타입은 8비트 정수 (0~255)
# 비어있는 바탕 검정색 그림
h, w = 500, 500
img = np.full((h, w, 3), bg_color, dtype=np.uint8)



# ======================================
# 2. 트리 몸통 그리기 (삼각형)
# 트리 꼭지점 (x, y)
tree_points = np.array([[250,100],[120,400],[380,400]], np.int32)
tree_points = tree_points.reshape((-1, 1, 2))

#트리모양 삼각형, 색채우기
cv2.polylines(img, [tree_points], isClosed=True, color=tree_color, thickness=2)

# 삼각형 색 채우기
cv2.fillPoly(img, [tree_points], tree_color)

# 동글이 모양으로 outline 잡기
t1 = np.array([250,150])
t2 = np.array([200,250])
t3 = np.array([300,250])
t4 = np.array([150,350])
t5 = np.array([350,350])
tree = [t1, t2, t3, t4, t5]
tree_r = 70
for i in range(len(tree)):
    cv2.circle(img, tree[i], tree_r, tree_color, -1)




# =============================
# 3. 오너먼트
# 옵션: 도형을 채우기 (-1).
b1 = np.array([230,200])
b2 = np.array([300,250])
b3 = np.array([220,300])
b4 = np.array([320,350])
b5 = np.array([190,380])
b6 = np.array([290,330])

b7 = np.array([270,150])
b8 = np.array([390,340])
b9 = np.array([130,310])

bauble = [b1, b2, b3, b4, b5, b6, b7, b8, b9]
bauble_r = 9
for i in range(len(bauble)):
    if i%3 ==0:
        cv2.circle(img, bauble[i], bauble_r, bauble_color1, -1)
    else:
        cv2.circle(img, bauble[i], bauble_r, bauble_color2, -1)




# ==================================
# 4. 별 토퍼
# 반지름 (바깥/안쪽), 별 좌표
R = 45   # outer radius
r = 25    # inner radius 귀욤통통하게 차이 별로 안내기
cx, cy = 250, 80

# 별 꼭짓점 배열 만들기
star_points = []
for i in range(10):
    angle = np.radians(i * 36 -90)  # 360/10 = 36도 간격, 윗부분가시 정렬 -90도
    
    # 짝수 i → 바깥 점, 홀수 i → 안쪽 점
    if i % 2 == 0:
        x = int(cx + R * np.cos(angle))
        y = int(cy + R * np.sin(angle))
    else:
        x = int(cx + r * np.cos(angle))
        y = int(cy + r * np.sin(angle))
    
    star_points.append([x, y])

star_points = np.array([star_points], np.int32)

# 별 색 채우기
cv2.fillPoly(img, star_points, topper_color)


# =========================
# 5. 별모양 가랜드

# 가랜드 곡선 그리기
def rotate_points(xs, ys, angle_deg):
    angle = np.radians(angle_deg)
    cos_a = np.cos(angle)
    sin_a = np.sin(angle)

    x_rot = xs * cos_a - ys * sin_a
    y_rot = xs * sin_a + ys * cos_a
    return x_rot, y_rot
# 가랜드 곡선 각도 기울이기
def rotate_points_center(xs, ys, angle_deg, cx, cy):
    xs_shifted = xs - cx
    ys_shifted = ys - cy
    xs_rot, ys_rot = rotate_points(xs_shifted, ys_shifted, angle_deg)
    xs_final = xs_rot + cx
    ys_final = ys_rot + cy
    return xs_final, ys_final


#가랜드1 위치
x1_start = 180
x1_end = 350
num_stars1 = 20    # 별 개수 

xs1 = np.linspace(x1_start, x1_end, num_stars1)
ys1 = 200 + 20 * np.sin(np.linspace(0, np.pi, num_stars1)) # 곡선 방정식(사인파)
cx1, cy1 = np.mean(xs1), np.mean(ys1)
xs1_rot, ys1_rot = rotate_points_center(xs1, ys1, 20, cx1, cy1)

#가랜드2 위치
x2_start = 130
x2_end = 400
num_stars2 = 28    # 별 개수 

xs2 = np.linspace(x2_start, x2_end, num_stars2)
ys2 = 320 + 20 * np.sin(np.linspace(0, np.pi, num_stars2))
cx2, cy2 = np.mean(xs2), np.mean(ys2)
xs2_rot, ys2_rot = rotate_points_center(xs2, ys2, 20, cx2, cy2)


# 미니 별을 가랜드 곡선위에 배치
def garland(xs, ys):
    for x, y in zip(xs, ys):
        jitter_x = random.randint(-10, 10)
        jitter_y = random.randint(-8, 8)

        cx = int(x + jitter_x)
        cy = int(y + jitter_y)

        # 미니 별모양
        mini_R = 5
        mini_r = 3

        # 미니별 꼭짓점 배열 만들기
        mini_star_points = []
        for i in range(10):
            angle = np.radians(i * 36 -90)  # 360/10 = 36도 간격, 윗부분가시 정렬 -90도
    
            # 짝수 i → 바깥 점, 홀수 i → 안쪽 점
            if i % 2 == 0:
                x = int(cx + mini_R * np.cos(angle))
                y = int(cy + mini_R * np.sin(angle))
            else:
                x = int(cx + mini_r * np.cos(angle))
                y = int(cy + mini_r * np.sin(angle))
    
            mini_star_points.append([x, y])

        mini_star_points = np.array([mini_star_points], np.int32)

        # 별 색 채우기
        cv2.fillPoly(img, mini_star_points, garland_color)

garland(xs1_rot, ys1_rot)
garland(xs2_rot, ys2_rot)


# ==============================
# 6. 눈
# 눈 개수
num_snow = 300

for _ in range(num_snow):
    # 1) 랜덤 좌표 샘플링
    x = np.random.randint(0, w)
    y = np.random.randint(0, h)

    # 2) 이 점이 삼각형 안/밖인지 확인
    #  > 0 : 내부, = 0 : 경계, < 0 : 외부
    dist = cv2.pointPolygonTest(tree_points, (x, y), False)

    if dist >= 0:
        # 트리 삼각형 안이거나 경계면 스킵
        continue
    elif y > 420:
        # 트리 아래쪽도 스킵
        continue

    # 3) 삼각형 바깥이면 작은 흰 점(눈) 그리기
    snow_r = np.random.randint(1, 4) # 눈 크기 랜덤
    cv2.circle(img, (x, y), snow_r, color=snow_color, thickness=-1)


# ================================
# 7. 쌓인 눈
# 윗부분
num_points = 200  # 곡선을 구성할 점 개수 
xs = np.linspace(0, w - 1, num_points)

# 눈 윗면의 기본 높이(화면 아래쪽에서 위로 얼마나 올라올지)
base_y = 390   # 이미지 높이의 80% 지점쯤에 눈 윗면
amplitude = 5          # 울렁이는 정도 (파도 높이)
waves = 6

# 0 ~ π 구간에서 사인파 → 양쪽이 자연스럽게 내려가는 모양
ys = base_y + amplitude * np.sin(np.linspace(0, waves*2*np.pi, num_points))

# 곡선 위 점들을 (x, y)로 묶기
snow_points = []
for x, y in zip(xs, ys):
    snow_points.append([int(x), int(y)])

# 아래 채우는 부분
snow_points.append([w - 1, h - 1]) # 오른쪽 아래 모서리
snow_points.append([0, h - 1]) # 왼쪽 아래 모서리
snow_points = np.array(snow_points, dtype=np.int32).reshape((-1, 1, 2))
cv2.fillPoly(img, [snow_points], snow_color)


# ==================================
#  8. 텍스트 출력: 제목 (흰색)
text = "A little tree full of quiet warmth"
font = cv2.FONT_HERSHEY_SCRIPT_SIMPLEX
font_scale = 1
thickness = 1

(text_w, text_h), baseline = cv2.getTextSize(text, font, font_scale, thickness)
text_x = int((w - text_w)/2)
text_y = h - 40

cv2.putText(img, text, (text_x, text_y), font, font_scale, text_color, thickness, cv2.LINE_AA)


# ======================================
# 이미지 표시
cv2.imshow('Drawing Canvas', img)

cv2.waitKey(0)

# 이미지 저장
cv2.imwrite('jieum_tree.jpg', img)
print(f"이미지 저장 완료")

cv2.destroyAllWindows()