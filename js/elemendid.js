
// Lehe laadimisel lisab Header, Footeri ning kalkulaatori elemendid vastavalt lehele
document.addEventListener("DOMContentLoaded", async () => {
  const header = document.querySelector("header");
  const footer = document.querySelector("footer");
  const headerTemplate = await laeTemplate("additional_html/templates.html", "header-template");
  const footerTemplate = await laeTemplate("additional_html/templates.html", "footer-template");
  await lisaTemplate(header, headerTemplate);
  await lisaTemplate(footer, footerTemplate);

  if (!window.location.pathname.endsWith("index.html")) {
    if (window.location.pathname.endsWith("semester.html")) {
      await initSemester();
    } else if (window.location.pathname.endsWith("oppekava.html")) {
      await initOppekava();
    }
    const calculatingSection = document.querySelector(".calculating-section");
    const calculatingTemplate = await laeTemplate("additional_html/templates.html", "calculating-section-template");
    await lisaTemplate(calculatingSection, calculatingTemplate);
  }
});

// Lisab Semestri alalehele kalkulaatori elmendid
async function initSemester() {
  const studiesContainer = document.querySelector(".studies-container");
  const rowTemplate = await laeTemplate("additional_html/templates.html", "study-row-template");
  const buttonTemplate = await laeTemplate("additional_html/templates.html", "button-template");
  for (let i = 0; i < 5; i++) {
    await lisaTemplate(studiesContainer, rowTemplate);
  }
  await lisaTemplate(studiesContainer, buttonTemplate);
}

// Lisab Õppekava alalehele kalkulaatori elmendid
async function initOppekava() {
  const rowTemplate = await laeTemplate("additional_html/templates.html", "study-row-template");
  const buttonTemplate = await laeTemplate("additional_html/templates.html", "button-template");
  const semesterContainers = document.querySelectorAll(".semester-block");
  for (const semesterContainer of semesterContainers) {
    const studiesContainer = semesterContainer.querySelector(".studies-container");
    for (let i = 0; i < 5; i++) {
      await lisaTemplate(studiesContainer, rowTemplate);
    }
      await lisaTemplate(studiesContainer, buttonTemplate);
  }
}

// Laeb template failist elemendi template'i
async function laeTemplate(file, templateId) {
  const response = await fetch(file);
  const html = await response.text();
  
  const parser = new DOMParser();
  const doc = parser.parseFromString(html, "text/html");
  
  return doc.getElementById(templateId);
}

// Lisab template'i klooni antud konteinerisse
async function lisaTemplate(container, template) {
  const row = template.content.cloneNode(true);
  container.appendChild(row);
}

// Lisab kalkulaatorile uue rea
async function lisaUusRida(button) {
  const container = button.closest(".studies-container");
  const template = await laeTemplate("additional_html/templates.html", "study-row-template");
  const row = template.content.cloneNode(true);
  const buttons = container.querySelector(".semester-btns");
  container.insertBefore(row, buttons);
}

// Kustutab kalkulaatori rea
function kustutaRida(button) {
  const row = button.closest(".study-row");
  row.remove();
}

// Tühjendab ühe semestri kõikide ridade sisud kalkulaatoris
function tühjendaRidadeSisud(button) {
  const container = button.closest(".studies-container");
  const rows = container.querySelectorAll(".study-row");
  rows.forEach(row => {
    const inputs = row.querySelectorAll("input, select");
    inputs.forEach(input => {
      input.value = "";
    });
  });
}
