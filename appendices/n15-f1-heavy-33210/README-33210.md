# Un quinteto: perfil exacto (3,3,2,1,0)

Tres filas pesadas de tamaños 3, 3 y 2, una solitaria y una vacía. El resultado no incluye una segunda solitaria ni cierra el caso general. Las líneas puras largas son arbitrarias.

Extraiga este ZIP junto con los apéndices de la reclamación 75 (`f1_32210_para_reclamacion_75.zip`, SHA-256 `e8ea85f70ed5addb70d27b6831513c97121af2d6d6d9d5086779b4e1252f3350`) y de la 76 (`f1_33200_para_reclamacion_76.zip`, SHA-256 `4dd9cce036b74e9c8db96d5bcf31dfcdeb40d8f62594180630abba5a12dd036a`). No se sobrescriben archivos. Siga la cadena de sus README para obtener `bank-33200.txt`, SHA-256 `15935de577b63be3e040ab04ee0fe53773a9940381006709b736ff52fc58a466`. El catálogo exterior, los automorfismos, el módulo `f1_isolated_verify.py` y el include `f1_three_heavy_exact.inc` se toman del apéndice de la 75. Los bancos no se duplican.

Las instrucciones de `f1_33210_proof.md` comprueban el manifiesto y los 32 testigos nuevos, reconstruyen `bank-33210.txt` (SHA-256 `3db3246c0b1bfbb47349bd69e0a44305df728e8f9958afe4b9942b3b1c482c9e`) y ejecutan once tramos disjuntos. El detalle de 683 documenta el único núcleo donde cambia el banco y muestra el antes y el después, un fallo y cero fallos, respectivamente.
