"My own AI agent. It is programmed with the help of Open AI´s GPT-6.3 model."

Zahlen = [3,7,12,4,9,15]
Ergebnis = 0
GrößerAlsFünf = 0
KleineZahlen = 0

for x in Zahlen:
    if x > 5:
        GrößerAlsFünf += 1
        Ergebnis += x

    else:
        KleineZahlen += 1

Durchschnitt = Ergebnis/GrößerAlsFünf

print("Ergebnis:", Ergebnis, 
      "GrößerAlsFünf:", GrößerAlsFünf, 
      "Durchschnitt:", Durchschnitt, 
      "KleineZahlen:", KleineZahlen)