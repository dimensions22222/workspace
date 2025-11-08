document.getElementById('equals').addEventListener('click',function(){
    solve();
})

function solve(){
    eqtn = document.getElementById('result').value;
    document.getElementById('result').value += " = "+ eval(eqtn);
}
// function create equation
function crt_eqtn(eqtn){
    document.getElementById('result').value += eqtn;
}

function clearResult() {
    document.getElementById("result").value = "";
}