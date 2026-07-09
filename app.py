import streamlit as st
import streamlit.components.v1 as components

# 페이지 기본 설정
st.set_page_config(page_title="지렁이 게임", page_icon="🐍", layout="centered")

st.title("🐍 스트림릿 지렁이 게임 (Snake Game)")
st.markdown("**키보드 방향키(⬆️⬇️⬅️➡️)**를 사용해서 사과를 먹고 점수를 올리세요!")

# 게임 로직을 담당하는 HTML/JavaScript 코드
snake_game_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  body {
    display: flex;
    justify-content: center;
    background-color: #0e1117;
    margin: 0;
    color: white;
    font-family: sans-serif;
  }
  canvas {
    background-color: #262730;
    border: 2px solid #4CAF50;
    border-radius: 5px;
    box-shadow: 0 4px 8px rgba(0,0,0,0.3);
  }
</style>
</head>
<body>
<canvas id="gameCanvas" width="400" height="400"></canvas>
<script>
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  let snake = [{x: 200, y: 200}];
  let food = {x: 100, y: 100};
  let dx = 20;
  let dy = 0;
  let score = 0;
  let gameLoop;

  function main() {
    if (hasGameEnded()) {
        ctx.fillStyle = "white";
        ctx.font = "30px Arial";
        ctx.textAlign = "center";
        ctx.fillText("Game Over!", canvas.width / 2, canvas.height / 2 - 20);
        ctx.font = "20px Arial";
        ctx.fillText("Score: " + score, canvas.width / 2, canvas.height / 2 + 20);
        ctx.fillText("새로고침하여 다시 시작", canvas.width / 2, canvas.height / 2 + 60);
        return;
    }
    gameLoop = setTimeout(function onTick() {
      clearCanvas();
      drawFood();
      advanceSnake();
      drawSnake();
      main();
    }, 100);
  }

  function clearCanvas() {
    ctx.fillStyle = "#262730";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  }

  function drawSnake() {
    snake.forEach(drawSnakePart);
  }

  function drawSnakePart(snakePart) {
    ctx.fillStyle = '#4CAF50';
    ctx.strokeStyle = '#1e3d20';
    ctx.fillRect(snakePart.x, snakePart.y, 20, 20);
    ctx.strokeRect(snakePart.x, snakePart.y, 20, 20);
  }

  function advanceSnake() {
    const head = {x: snake[0].x + dx, y: snake[0].y + dy};
    snake.unshift(head);
    const didEatFood = snake[0].x === food.x && snake[0].y === food.y;
    
    if (didEatFood) {
      score += 10;
      generateFood();
    } else {
      snake.pop();
    }
  }

  function drawFood() {
    ctx.fillStyle = '#FF4B4B';
    ctx.strokeStyle = '#8B0000';
    ctx.fillRect(food.x, food.y, 20, 20);
    ctx.strokeRect(food.x, food.y, 20, 20);
  }

  function randomTen(min, max) {
    return Math.round((Math.random() * (max - min) + min) / 20) * 20;
  }

  function generateFood() {
    food.x = randomTen(0, canvas.width - 20);
    food.y = randomTen(0, canvas.height - 20);
    snake.forEach(function has_snake_eaten_food(part) {
      if (part.x === food.x && part.y === food.y) generateFood();
    });
  }

  function hasGameEnded() {
    for (let i = 4; i < snake.length; i++) {
      if (snake[i].x === snake[0].x && snake[i].y === snake[0].y) return true;
    }
    const hitLeftWall = snake[0].x < 0;
    const hitRightWall = snake[0].x >= canvas.width;
    const hitToptWall = snake[0].y < 0;
    const hitBottomWall = snake[0].y >= canvas.height;
    return hitLeftWall || hitRightWall || hitToptWall || hitBottomWall;
  }

  document.addEventListener("keydown", changeDirection);

  function changeDirection(event) {
    const LEFT_KEY = 37;
    const RIGHT_KEY = 39;
    const UP_KEY = 38;
    const DOWN_KEY = 40;

    const keyPressed = event.keyCode;
    const goingUp = dy === -20;
    const goingDown = dy === 20;
    const goingRight = dx === 20;
    const goingLeft = dx === -20;

    // 게임 중 방향키를 눌렀을 때 브라우저 스크롤이 움직이는 것을 방지
    if ([LEFT_KEY, UP_KEY, RIGHT_KEY, DOWN_KEY].indexOf(keyPressed) > -1) {
        event.preventDefault();
    }

    if (keyPressed === LEFT_KEY && !goingRight) { dx = -20; dy = 0; }
    if (keyPressed === UP_KEY && !goingDown) { dx = 0; dy = -20; }
    if (keyPressed === RIGHT_KEY && !goingLeft) { dx = 20; dy = 0; }
    if (keyPressed === DOWN_KEY && !goingUp) { dx = 0; dy = 20; }
  }

  main();
</script>
</body>
</html>
"""

# HTML 컴포넌트를 스트림릿 화면에 렌더링 (높이를 넉넉하게 450으로 설정)
components.html(snake_game_html, height=450)

st.caption("팁: 게임 화면을 한 번 클릭한 뒤 방향키를 조작하세요.")
