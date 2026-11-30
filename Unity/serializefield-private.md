# private 필드를 인스펙터에 노출하려면 [SerializeField]

## 상황

인스펙터에서 값을 조정하려고 필드를 `public`으로 열었더니, 다른 스크립트에서도 마음대로 바꿀 수 있게 돼버림.

## 배운 것

`[SerializeField]`를 붙이면 `private`을 유지한 채 인스펙터에 노출되고 직렬화도 돼요.
실무에서는 `public` 필드보다 이 방식을 더 많이 씁니다.

```csharp
public class Player : MonoBehaviour
{
    [SerializeField] private float moveSpeed = 5f;

    // 외부에는 읽기만 허용
    public float MoveSpeed => moveSpeed;
}
```

반대로 `public`인데 인스펙터에서 숨기고 싶으면 `[HideInInspector]`,
직렬화 자체를 막고 싶으면 `[System.NonSerialized]`를 써요.

## 참고

- https://docs.unity3d.com/ScriptReference/SerializeField.html
