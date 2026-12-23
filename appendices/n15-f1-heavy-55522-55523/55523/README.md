# Apéndice autocontenido F1: (5,5,5,2,3)

Reconstruye los núcleos, simetrías y bancos de coloraciones verificados reutilizados hasta el apéndice 5544. Agrega 1560 variantes dedicadas únicamente a este perfil y verifica el banco final por SHA-256.

```
sha256sum -c SHA256SUMS
bash rebuild-bank.sh
g++ -O3 -Wall -Wextra -std=c++17 f1_55523.cpp -o f1-55523
./f1-55523 < bank-55523.txt
```

El replay cubre los 4.919 núcleos. Debe terminar con código 0 y el stdout del recibo `f1_55523_receipt.txt`. No requiere datos ajenos al archivo.
