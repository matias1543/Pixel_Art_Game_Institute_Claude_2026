// Ejercicio 2 (Motores): aplica automáticamente la configuración de pixel art
// a toda textura que se importe dentro de Assets/Arte/.
// Guardar este archivo en una carpeta llamada "Editor" (ej. Assets/Editor/PixelArtImporter.cs).
using UnityEditor;
using UnityEngine;

public class PixelArtImporter : AssetPostprocessor
{
    private const string CarpetaArte = "Assets/Arte/";
    private const int PixelsPorUnidad = 16; // = tamaño del tile

    void OnPreprocessTexture()
    {
        if (!assetPath.StartsWith(CarpetaArte)) return;

        var importer = (TextureImporter)assetImporter;

        // Solo la primera vez: después se respetan los cambios manuales (ej. Sprite Mode Multiple)
        if (!importer.importSettingsMissing) return;

        importer.textureType = TextureImporterType.Sprite;
        importer.spritePixelsPerUnit = PixelsPorUnidad;
        importer.filterMode = FilterMode.Point;
        importer.textureCompression = TextureImporterCompression.Uncompressed;
        importer.mipmapEnabled = false;
        importer.wrapMode = TextureWrapMode.Clamp;
        importer.alphaIsTransparency = true;

        // Pivote en los pies (abajo al centro)
        var settings = new TextureImporterSettings();
        importer.ReadTextureSettings(settings);
        settings.spriteAlignment = (int)SpriteAlignment.BottomCenter;
        importer.SetTextureSettings(settings);
    }
}
