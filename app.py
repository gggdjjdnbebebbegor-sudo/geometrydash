from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """

<!DOCTYPE html>

<html>

<head>

<title>Geometry Dash</title>

<style>

body{
    margin:0;
    overflow:hidden;
    background:black;
}

canvas{
    background:#111;
    display:block;
    margin:auto;
}

</style>

</head>

<body>

<canvas id="game" width="1200" height="600"></canvas>

<script>

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

let player = {
    x:150,
    y:300,
    size:50,
    velY:0,
    grounded:false
};

let gravity = 0.8;

let spikes = [];

for(let i = 0; i < 5; i++){

    spikes.push({
        x:800 + i * 350,
        y:360,
        size:40
    });
}

let score = 0;

document.addEventListener("keydown", (e)=>{

    if(e.code === "Space" && player.grounded){

        player.velY = -15;
        player.grounded = false;
    }
});

function drawPlayer(){

    ctx.save();

    ctx.translate(
        player.x + player.size / 2,
        player.y + player.size / 2
    );

    ctx.fillStyle = "cyan";

    ctx.fillRect(
        -player.size/2,
        -player.size/2,
        player.size,
        player.size
    );

    ctx.restore();
}

function drawSpikes(){

    ctx.fillStyle = "red";

    spikes.forEach(spike=>{

        ctx.beginPath();

        ctx.moveTo(spike.x, spike.y + spike.size);

        ctx.lineTo(
            spike.x + spike.size / 2,
            spike.y
        );

        ctx.lineTo(
            spike.x + spike.size,
            spike.y + spike.size
        );

        ctx.fill();
    });
}

function update(){

    ctx.clearRect(0,0,canvas.width,canvas.height);

    // фон
    ctx.fillStyle = "#111";
    ctx.fillRect(0,0,canvas.width,canvas.height);

    // пол
    ctx.fillStyle = "#333";
    ctx.fillRect(0,400,canvas.width,200);

    // физика
    player.velY += gravity;
    player.y += player.velY;

    if(player.y >= 350){

        player.y = 350;
        player.velY = 0;
        player.grounded = true;
    }

    // шипы
    spikes.forEach(spike=>{

        spike.x -= 6;

        if(spike.x < -50){

            spike.x = 1200 + Math.random() * 400;

            score++;
        }

        // столкновение
        if(
            player.x < spike.x + spike.size &&
            player.x + player.size > spike.x &&
            player.y < spike.y + spike.size &&
            player.y + player.size > spike.y
        ){

            alert("GAME OVER");

            location.reload();
        }
    });

    drawPlayer();
    drawSpikes();

    // score
    ctx.fillStyle = "white";
    ctx.font = "40px Arial";
    ctx.fillText("Score: " + score, 20, 50);

    requestAnimationFrame(update);
}

update();

</script>

</body>

</html>

"""

app.run(debug=True)

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Сайт работает"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)