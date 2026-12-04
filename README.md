Idean kolikkopelissä on yksinkertainen ns slottipeli, mutta pienellä twistillä. Tuntuu että ensimmäisellä peli kerralla voittaa paremmin, rahat vähissä niin yhtäkkiä antaa toivoa, ja muita twistejä. Kiinnostus tekemään tätä tuli kun halusin alkaa oppimaan miten slottien rtp toimii ja miten niitä pystyy muokkaamaan ja mitä vaikutusta näitä muuttamalla on.

## Tietokanta

PostgreSQL pyörii Docker-kontissa. Käynnistä se projektin juuresta:

```powershell
docker compose up -d postgres
```

Alustus luo taulut malleista ja lisää pelaajan `player1` sekä pelin `classic`, jos niitä ei ole. Backend ei tee tätä käynnistyessään.

1. Avaa Run and Debug.
2. Valitse **Alusta tietokanta**.
3. Paina käynnistystä. Onnistuminen tulostaa `Seed OK`.

Sama komento terminaalissa, kun `backend/.venv` on olemassa:

```powershell
cd backend
.\.venv\Scripts\python.exe -m db.seed
```

Yhteys paikallisesti: `localhost:5432`, käyttäjä `kolikkopeli`, salasana `kolikkopeli`, tietokanta `kolikkopeli`.

```powershell
docker exec -it kolikkopeli-postgres psql -U kolikkopeli -d kolikkopeli
```

`psql`-kehotteessa taulut näkyvät komennolla `\dt`.

Projektin juuresta. Tämä poistaa kontin ja kaiken siihen tallennetun datan.
```powershell
docker compose down -v
```

## Käynnistys (backend)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

## Käynnistys (frontend)
```powershell
cd frontend
npm install
npm start
```

## Tehtävälista
- [ ] Kirjautuminen käyttäjille
- [ ] Admin-paneeli, jotta RTP:tä voi hallita
- [ ] RTP-manipulaatio myös pyöräytysten mukaan
- [ ] Testien teko ja pipeline

