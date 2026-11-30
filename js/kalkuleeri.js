// Loob CGI jaoks URL parameetrid ning saadab need kalkulaatorisse, seejärel lisab tulemuse lehele
async function kalkuleeri() {
    // Tulemuse kuvamise element
    const tulemusElement = document.getElementById("tulemus");

    const params = new URLSearchParams();

    // Lävend
    const soovitud = document.getElementById("desired-threshold").value.trim();
    if (soovitud === "") {
        tulemusElement.textContent = "Palun sisesta soovitud lävend.";
        return;
    }
    params.append("soovitud", soovitud);

    // Hinded ja mahud, igal real 1 select, seega teeme selectide kaupa
    const selects = document.querySelectorAll("select");

    for (const hinneElement of selects) {
        if (hinneElement.offsetParent === null) continue;

        // Leia hinded ja samal read olevad mahud
        const rida = hinneElement.closest("tr") || hinneElement.parentElement;
        const sisendid = rida.querySelectorAll("input");
        const mahtElement = sisendid[sisendid.length - 1];

        const hinne = hinneElement.value.trim();
        const maht = mahtElement.value.trim();

        // Jätame välja hinde ja mahuta read
        if (hinne === "" && maht === "") continue;

        // Kui hinne on sisestatud, kuid maht puudub, siis kuvame veateate
        if (hinne !== "" && maht === "") {
            tulemusElement.textContent = "Palun sisesta EAP maht kõikidele ridadele, kus hinne on valitud.";
            return;
        }

        params.append("hinne", hinne);
        params.append("maht", maht);
    }

    // Saadab andmed kalkulaatorile ja kuvab tulemuse
    const response = await fetch("/cgi-bin/kalkuleeri.py?" + params.toString());
    const vastus = await response.text();
    tulemusElement.textContent = vastus;
}
