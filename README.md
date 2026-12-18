# 장기 코치 엔진 소스 (Fairy-Stockfish 수정본)

Android 앱 "장기 코치"에 들어 있는 장기 엔진의 전체 소스입니다.
엔진은 [Fairy-Stockfish](https://github.com/fairy-stockfish/Fairy-Stockfish)이며 GPL-3.0 라이선스를 따릅니다 (`Copying.txt`).

## 바꾼 점
`src/`에는 아래 패치가 이미 적용되어 있습니다. 패치 스크립트도 함께 둡니다.
- `janggi-coach-patch.py`: 200수(gamePly) 점수 판정
- `janggi-coach-patch2.py`: 10점 이하 즉시 패배 규칙(한 1.5점 덤) — PointsRule / PointsWeight
- `janggi-coach-patch3.py`: 200수 점수 판정을 외통 값 대신 점수 차에 비례한 큰 값으로 평가

## Android(arm64) 빌드
NDK clang으로:
```
clang++ --target=aarch64-linux-android26 -O3 -DLARGEBOARDS -DPRECOMPUTED_MAGICS -DNNUE_EMBEDDING_OFF \
  -DIS_64BIT -DUSE_POPCNT -DUSE_NEON -flto=thin -static-libstdc++ -pie \
  -Wl,-z,max-page-size=16384 -Wl,-z,common-page-size=16384 \
  $(ls src/*.cpp | grep -v 'pyffish\|ffishjs') src/nnue/*.cpp \
  src/nnue/features/*.cpp src/syzygy/*.cpp -o fairy-stockfish-arm64
```
앱에서는 이 실행 파일을 `libfsf.so` 이름으로 넣어 별도 프로세스로 실행하고, 장기 NNUE(`janggi-9991472750de.nnue`, Fairy-Stockfish 프로젝트 배포본)를 씁니다.
