# Reclamación 78: un quinteto, perfil (4,2,2,1,0)

Resultado para el perfil exacto de alzadas indicado: tres filas pesadas, una solitaria y una fila vacía, con un único quinteto y las demás líneas de tamaño a lo sumo cuatro. Las líneas puras largas son arbitrarias. No incluye una segunda solitaria ni otros perfiles.

Use el apéndice de la reclamación 75 (`f1_32210_para_reclamacion_75.zip`, SHA-256 `e8ea85f70ed5addb70d27b6831513c97121af2d6d6d9d5086779b4e1252f3350`) para obtener y verificar su banco intermedio `bank-523-v2.txt`, los automorfismos y el include C++. Aquí no se usa el banco final 32210 ni se añaden variantes. Extraiga este ZIP en el mismo directorio que el de la 75; no se sobrescribe ningún archivo.

```sh
sha256sum -c SHA256SUMS-42210
gzip -dc bank-523-v2.txt.gz > bank-523-v2.txt
printf '%s\n' 'a2d7b0aec5d16166562188302c547235279afb4cdde135b11aa44aaf868bc3fc  bank-523-v2.txt' | sha256sum -c -
```

Siga `f1_42210_proof.md` para compilar con GNU C++17 y recorrer los seis intervalos. El recibo original (SHA-256 `266bc13632f3cd7f93455f2cefb5bf36c51b4b774a37aafb3bea3d931278e3bc`) fija el resultado: 4.919 núcleos, 41.986.843 pares representantes, 958.587.885 solicitudes de solitaria, 42.398 llamadas exactas y cero fallos.
