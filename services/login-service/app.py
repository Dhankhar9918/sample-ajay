
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Dheeraj - Welcome App</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            font-family: Arial, sans-serif;

            background: linear-gradient(
                135deg,
                #b5f58a,
                #76eeb1
            );
        }

        .container {
            width: 90%;
            max-width: 650px;
            padding: 80px 35px;

            background: #f0fff3;
            border-radius: 45px;

            text-align: center;

            box-shadow: 0 15px 40px
                rgba(0, 100, 50, 0.12);
        }

        .icon {
            width: 180px;
            height: 180px;

            margin: 0 auto 45px;

            display: flex;
            justify-content: center;
            align-items: center;

            background: #078e53;
            border-radius: 50%;

            font-size: 85px;
        }

        h1 {
            color: #155c38;
            font-size: 55px;
            margin-bottom: 30px;
        }

        h2 {
            color: #16804b;
            font-size: 38px;
            margin-bottom: 30px;
        }

        p {
            color: #71808a;
            font-size: 25px;
            line-height: 1.8;
            margin-bottom: 35px;
        }

        button {
            padding: 22px 55px;
            border: none;
            border-radius: 50px;

            background: linear-gradient(
                90deg,
                #12a45c,
                #07885e
            );

            color: white;
            font-size: 22px;
            font-weight: bold;

            cursor: pointer;
        }

        button:hover {
            transform: scale(1.05);
        }

        .footer {
            margin-top: 55px;
            color: #9aa5a0;
            font-size: 20px;
            letter-spacing: 2px;
        }

        @media (max-width: 500px) {
            .container {
                padding: 55px 20px;
            }

            .icon {
                width: 140px;
                height: 140px;
                font-size: 65px;
            }

            h1 {
                font-size: 40px;
            }

            h2 {
                font-size: 30px;
            }

            p {
                font-size: 19px;
            }
        }
    </style>
</head>

<body>

    <div class="container">

        <div class="icon">
            👋
        </div>

        <h1>Hi All!</h1>

        <h2>I'm Dheeraj</h2>

        <p>
            Welcome to my application!<br>
            I'm glad you're here. Explore and enjoy!
        </p>

        <button onclick="getStarted()">
            Get Started →
        </button>

        <div class="footer">
            ✨ THANKS FOR VISITING ✨
        </div>

    </div>

    <script>
        function getStarted() {
            alert("Welcome! Thanks for visiting my application.");
        }
    </script>

</body>
</html>
