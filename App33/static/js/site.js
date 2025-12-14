class Base64 {
    static #textEncoder = new TextEncoder();
    static #textDecoder = new TextDecoder();

    // https://datatracker.ietf.org/doc/html/rfc4648#section-4
    static encode = (str) => btoa(String.fromCharCode(...Base64.#textEncoder.encode(str)));
    static decode = (str) => Base64.#textDecoder.decode(Uint8Array.from(atob(str), c => c.charCodeAt(0)));
    
    // https://datatracker.ietf.org/doc/html/rfc4648#section-5
    static encodeUrl = (str) => this.encode(str).replace(/\+/g, '-').replace(/\//g, '_'); //.replace(/=+$/, '');
    static decodeUrl = (str) => this.decode(str.replace(/\-/g, '+').replace(/\_/g, '/'));

    static jwtEncodeBody = (header, payload) => this.encodeUrl(JSON.stringify(header)) + '.' + this.encodeUrl(JSON.stringify(payload));
    static jwtDecodePayload = (jwt) => JSON.parse(this.decodeUrl(jwt.split('.')[1]));
}

document.addEventListener('DOMContentLoaded', () => {
    console.log('Script works');
    let btn = document.getElementById("btn-seed");
    if(btn) {btn.addEventListener('click', btnSeedClick);}

    btn = document.getElementById("auth-modal-btn");
    if(btn) {btn.addEventListener('click', btnAuthModalClick);}

    btn = document.getElementById("btn-auth-test");
    if(btn) {btn.addEventListener('click', btnAuthTestClick);}

    btn = document.getElementById("btn-no-header-test");
    if(btn) {btn.addEventListener('click', btnAuthTestHeaderClick);}

    btn = document.getElementById("btn-invalid-scheme");
    if(btn) { btn.addEventListener('click', btnInvalidSchemeClick); }
});

function btnAuthTestHeaderClick() {
    fetch("/test/", { method: "GET" })
        .then(r => r.text()).then(alert);
}

function btnAuthTestClick(){
    if(typeof window.auth_token == 'undefined'){
        alert("Необходимо аудентификоваться");
    }
    else {
        fetch("/test/", {
            
            method: "GET",
            headers: {
                "Authorization": "Basic " + window.auth_token
            }
        }).then(r => {
            r.text().then(alert);
        });
    }

}

function btnAuthModalClick(){
    const loginInput = document.getElementById("auth-modal-login");
    if(!loginInput) throw "auth-modal-login input not found";
    const passwordInput = document.getElementById("auth-modal-password");
    if(!passwordInput) throw "auth-modal-password input not found";
    let isOK = true;
    const login = loginInput.value;
    if(!login || login.includes(':')) {
        loginInput.classList.add("is-invalid");
        isOK = false;
    }
    else {
        loginInput.classList.remove("is-invalid");
    }

    const password = passwordInput.value;
    if(!password || password.length < 3) {
        passwordInput.classList.add("is-invalid");
        isOK = false;
    }
    else {
        passwordInput.classList.remove("is-invalid");
    }

    if(isOK) {
        let userPass = login + ':' + password;
        let credentials = Base64.encode(userPass);
        fetch("/auth/", {
            method: "GET",
            headers: {
                "Authorization": "Basic " + credentials
            }
        }).then(r => {
            const err = document.getElementById("auth-error");
            if(r.ok) {
                err.classList.add("d-none");
                err.textContent = "";

                r.text().then(t => {
                    window.auth_token =t;
                    var myModalEl = document.getElementById('authModal');
                    var modal = bootstrap.Modal.getInstance(myModalEl)
                    modal.hide();
                });
            }
            else {
                r.text().then(msg => {
                    err.textContent = msg;
                    err.classList.remove("d-none");
                });
            }
        });
    }
}

function btnSeedClick() {
    if(confirm("Это вельми не безопасное действие. Подтверждаете?")) {
        fetch('/seed/', {
            method: "PATCH"
        }). then(r => r.json())
        .then(j => {
            console.log(j)
        })  
    }
}

function btnInvalidSchemeClick() {
    fetch("/invalid-scheme/", { method: "POST" })
        .then(async r => {
            const text = await r.text();
            alert(`Status: ${r.status}\nMessage: ${text}`);
        })
        .catch(err => alert("Ошибка: " + err));
}