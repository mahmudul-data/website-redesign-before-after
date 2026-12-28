$(document).ready(function () {
  var n = 0, img = $('#slider img');
  img.hide().eq(0).show();
  setInterval(function () { img.eq(n).fadeOut(900); n = (n + 1) % img.length; img.eq(n).fadeIn(900); }, 4000);
});
