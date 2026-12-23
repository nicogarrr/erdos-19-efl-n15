# Apéndice reproducible: F1 (5,5,4,4) con o sin solitaria

```
sha256sum -c SHA256SUMS
bash rebuild-bank.sh
g++ -O3 -Wall -Wextra -std=c++17 f1_5544.cpp -o f1-5544
./f1-5544 < bank-5544.txt
```

Python 3 sin deshabilitar `assert`, Bash y un compilador C++17 son suficientes. El banco final es específico de este replay. Se reconstruye a partir de los núcleos originales y de los bancos de coloraciones ya comprobados, más 9.738 y 967 variantes propias de este caso. La prueba y el `receipt` explican y registran el alcance. No necesita ningún banco binario externo ni el proceso que descubrió los testigos.
