function loadComponent(file, elementTag) {
  fetch(file)
    .then(response => response.text())
    .then(data => {
      document.getElementsByTagName(elementTag)[0].innerHTML = data;
    });
}

document.addEventListener('DOMContentLoaded', () => {
  loadComponent('additional_html/header.html', 'header');
  loadComponent('additional_html/footer.html', 'footer');
});