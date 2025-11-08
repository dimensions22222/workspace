// The DOM
let menu_icon = document.getElementById('icon');
console.log(menu_icon);
let dropdown = document.getElementById('drpdwn');
let head = document.querySelector('.h1');
let btn = document.getElementById('btn');
let


// menu_icon is your div element with icon id
menu_icon.addEventListener('click', ()=> {
    if (dropdown.style.display == 'none') {
        dropdown.style.display = 'flex';
    }else{
        dropdown.style.display = 'none';
    }
});
