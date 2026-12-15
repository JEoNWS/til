# CPU & GPU

## 배운 것

DirectX 에서 CPU는 GPU 한테 명령만 내린다. 즉 GPU 가 작업하는걸 기다리지 않는다.

따라서 GPU 가 리소스를 읽는 도중에 CPU가 해당 리소스를 수정하면 큰일난다.

이걸 막기 위해서 GPU는 Fence라는 걸 CPU 한테 넘겨준다.

CPU는 Fence를 보고 지금 GPU가 어디까지 그렸나를 확인한 다음 만약 덮어 쓰게 되는경우 GPU를 기다린다.

DirectX11 에서는 해당 작업을 드라이버가 대신 해줬다.  

DirectX12 에서는 Barrier로 해당 리소스의 상태를 바꿔서 막는다. 
