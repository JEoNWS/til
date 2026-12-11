# LOD

## 배운 것

LOD (Level of Detail)은 멀리 있는 물체를 낮은 해상도로 그리는 기법.

Level 마다 VB 랑 IB를 세팅해줌.

- 만약 인스턴싱이랑 같이 사용한다면 Draw가 Level 마다 불리기 때문에 SV_InstanceId로 물체 분리가 안됨. 따라서 Level이 시작되는 index를 CB로 넘겨줌.
