# Apéndice autocontenido F1: (5,5,5,2,2)

Reconstruye los núcleos, simetrías y bancos de coloraciones verificados reutilizados hasta el apéndice 5544. Agrega 312 variantes dedicadas únicamente a este perfil y verifica el banco final por SHA-256.

```
sha256sum -c SHA256SUMS
bash rebuild-bank.sh
g++ -O3 -Wall -Wextra -std=c++17 f1_55522.cpp -o f1-55522
./f1-55522 < bank-55522.txt
```

El replay cubre los 4.919 núcleos. Debe terminar con código 0 y el stdout del recibo `f1_55522_receipt.txt`. No requiere datos ajenos al archivo.
