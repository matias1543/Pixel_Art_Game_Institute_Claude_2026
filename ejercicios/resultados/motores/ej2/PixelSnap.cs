// Ejercicio 2 (Motores): ajusta el dibujo de un sprite a la grilla de píxeles.
// Útil si la Pixel Perfect Camera no tiene Grid Snapping activado.
// Poner en el objeto raíz; el SpriteRenderer va en un hijo.
using UnityEngine;

public class PixelSnap : MonoBehaviour
{
    [SerializeField] private Transform visual;        // hijo con el SpriteRenderer
    [SerializeField] private int pixelsPorUnidad = 16;

    void LateUpdate()
    {
        Vector3 pos = transform.position;
        Vector3 ajustada = new Vector3(
            Mathf.Round(pos.x * pixelsPorUnidad) / pixelsPorUnidad,
            Mathf.Round(pos.y * pixelsPorUnidad) / pixelsPorUnidad,
            pos.z);

        // Solo se corre el dibujo; la física sigue usando la posición real
        visual.position = ajustada;
    }
}
