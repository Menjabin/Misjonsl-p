# Misjonsløp

Dette er et lite prosjekt for å gjøre det enklere å arrangere misjonsløp.
Legg riktig sponsordata i en CSV-fil og kjør `main.py` for å automatisk sende ut meldinger til alle sponsorer.
Merk at programmet ikke krever andre bibliotek enn det som allerede er innebygd i Python.
Programmet må kjøres på en Mac, og meldingene vil sendes fra den innloggede brukerens telefonnummer.

## Hvordan forberede data

1. Motta svar fra sponsorer i et skjema gjennom f.eks. Google Forms.
2. Lagre svarene som et regneark
3. Legg til en kolonne `Antall runder` med informasjon om hvor mange runder som faktisk ble løpt. Det enkleste er å bare gjøre dette manuelt for hver rad, dessverre.
4. Last ned regnearket som en CSV-fil, og legg den i denne mappen.

Se eksempelet i filen `test.csv` hvis du er usikker.
Merk at programmet er avhengig av at kolonnene er på nøyaktig samme plass som i `test.csv`.