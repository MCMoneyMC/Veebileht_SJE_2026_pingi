document.addEventListener("DOMContentLoaded", async () => {
  const header = document.querySelector("header");
  const footer = document.querySelector("footer");
  const headerTemplate = await laeTemplate("additional_html/templates.html", "header-template");
  const footerTemplate = await laeTemplate("additional_html/templates.html", "footer-template");
  await lisaTemplate(header, headerTemplate);
  await lisaTemplate(footer, footerTemplate);

  if (window.location.pathname.endsWith("semester.html")) {
    await initSemester();
  } else if (window.location.pathname.endsWith("oppekava.html")) {
    await initOppekava();
  }
  const calculatingSection = document.querySelector(".calculating-section");
  const calculatingTemplate = await laeTemplate("additional_html/templates.html", "calculating-section-template");
  await lisaTemplate(calculatingSection, calculatingTemplate);
});

async function initSemester() {
  const studiesContainer = document.querySelector(".studies-container");
  const rowTemplate = await laeTemplate("additional_html/templates.html", "study-row-template");
  const buttonTemplate = await laeTemplate("additional_html/templates.html", "button-template");
  for (let i = 0; i < 5; i++) {
    await lisaTemplate(studiesContainer, rowTemplate);
  }
  await lisaTemplate(studiesContainer, buttonTemplate);
}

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

async function laeTemplate(file, templateId) {
  const response = await fetch(file);
  const html = await response.text();
  
  const parser = new DOMParser();
  const doc = parser.parseFromString(html, "text/html");
  
  return doc.getElementById(templateId);
}

async function lisaTemplate(container, template) {
  const row = template.content.cloneNode(true);
  container.appendChild(row);
}

async function lisaUusRida(button) {
  const container = button.closest(".studies-container");
  const template = await laeTemplate("additional_html/templates.html", "study-row-template");
  const row = template.content.cloneNode(true);
  const buttons = container.querySelector(".semester-btns");
  container.insertBefore(row, buttons);
}

function kustutaRida(button) {
  const row = button.closest(".study-row");
  row.remove();
}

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
