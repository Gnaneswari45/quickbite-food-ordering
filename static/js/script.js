function addToCart(name,price){

    let cart = JSON.parse(localStorage.getItem("cart")) || [];

    let existingItem = cart.find(item => item.name === name);

    

    if(existingItem){

        existingItem.quantity += 1;

    }

    else{

        cart.push({
            name:name,
            price:price,
            quantity:1
        });

    }

    localStorage.setItem("cart", JSON.stringify(cart));

    updateCartCount();

    alert(name + " added to cart!");

}

function updateCartCount(){

    let cart = JSON.parse(localStorage.getItem("cart")) || [];

    let count = 0;

    cart.forEach(item => {

        count += item.quantity;

    });

    document.getElementById("cart-count").innerText = count;

}

// SEARCH FUNCTION

function searchFood(){

    let input = document.getElementById("searchInput").value.toLowerCase();

    let items = document.getElementsByClassName("food-item");

    for(let i = 0; i < items.length; i++){

        let text = items[i].innerText.toLowerCase();

        if(text.includes(input)){

            items[i].style.display = "block";

        }

        else{

            items[i].style.display = "none";

        }

    }

}

// FILTER FUNCTION

function filterFood(category){

    let items = document.getElementsByClassName("food-item");

    for(let i = 0; i < items.length; i++){

        if(category == "all"){

            items[i].style.display = "block";

        }

        else if(items[i].classList.contains(category)){

            items[i].style.display = "block";

        }

        else{

            items[i].style.display = "none";

        }

    }

}

updateCartCount();