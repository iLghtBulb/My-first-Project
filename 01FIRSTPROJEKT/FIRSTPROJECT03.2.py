"My own AI agent. It is programmed with the help of Open AI´s GPT-6.3 model."

Zahlen = [1,2,3,4,5]
Ergebnis = 0
GrößerAlsFünf = 0
KleineZahlen = 0

for x in Zahlen:
    if x > 5:
        GrößerAlsFünf += 1
        Ergebnis += x

    else:
        KleineZahlen += 1

if GrößerAlsFünf > 0:
    Durchschnitt = Ergebnis/GrößerAlsFünf

    print("GrößerAlsFünf:", GrößerAlsFünf,
          "Durchschnitt:", Durchschnitt)

else: 
    print("GrößerAlsFünf:", 0,
    "Durchschnitt: unknown")


print("Ergebnis:", Ergebnis,
      "KleineZahlen:", KleineZahlen)