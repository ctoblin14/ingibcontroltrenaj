document.getElementById('randomRedirectImage');
document.addEventListener('click', function() {
var random = Math.floor(Math.random() * 2);
var pages = ['page1.html', 'page2.html'];
window.location.href = pages[random];
});
};