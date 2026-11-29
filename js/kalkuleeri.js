async function kalkuleeri() {
    const tulemusElement = document.getElementById("tulemus");
    const params = new URLSearchParams();

    const soovitud = document.getElementById("desired-threshold").value.trim();
    if (soovitud === "") {
        tulemusElement.textContent = "Palun sisesta soovitud lävend.";
        return;
    }
    params.append("soovitud", soovitud);

    const selects = document.querySelectorAll("select");

    for (const hinneElement of selects) {
        if (hinneElement.offsetParent === null) continue;

        const rida = hinneElement.closest("tr") || hinneElement.parentElement;
        const sisendid = rida.querySelectorAll("input");
        const mahtElement = sisendid[sisendid.length - 1];

        const hinne = hinneElement.value.trim();
        const maht = mahtElement.value.trim();

        if (hinne === "" && maht === "") continue;

        if (hinne !== "" && maht === "") {
            tulemusElement.textContent = "Palun sisesta EAP maht kõikidele ridadele, kus hinne on valitud.";
            return;
        }

        params.append("hinne", hinne);
        params.append("maht", maht);
    }

    const response = await fetch("/cgi-bin/kalkuleeri.py?" + params.toString());
    const vastus = await response.text();
    tulemusElement.textContent = vastus;
}
