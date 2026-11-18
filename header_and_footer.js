function loadComponent(file, elementTag) {
  fetch(file)
    .then(response => response.text())
    .then(data => {
      document.getElementsByTagName(elementTag)[0].innerHTML = data;
    });
}

document.addEventListener('DOMContentLoaded', () => {
  loadComponent('header.html', 'header');
  loadComponent('footer.html', 'footer');
});