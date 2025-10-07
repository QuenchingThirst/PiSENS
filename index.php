<?php
$script = __DIR__ . DIRECTORY_SEPARATOR . "PiSENS/argumentParser.py";
exec("python $script temperature 2>&1", $out, $status);
exec("python $script humidity 2>&1", $out1, $status1);
exec("python $script pressure 2>&1", $out2, $status2);

// Save Temperature
if(array_key_exists('save_button', $_POST)) {
    button1();
}
function button1() {
    $script = __DIR__ . DIRECTORY_SEPARATOR . "PiSENS/argumentParser.py";
    exec("python $script temperature 2>&1", $out, $status);

    $servername = "localhost";
    $username = "fynn";
    $password = "miloandsprinkles";
    $dbname = "pisens";
    $conn = new mysqli($servername, $username, $password, $dbname);
    if ($conn->connect_error) {
        die("Connection failed: " . $conn->connect_error);
    }
    $sql = "INSERT INTO temperature (value) VALUES (" . $out[0] . ")";
    $conn->query($sql);
    $conn->close();
}

// Save Humidity
if (array_key_exists('save_humidity', $_POST)) {
    button2();
}
function button2() {
    $script = __DIR__ . DIRECTORY_SEPARATOR . "PiSENS/argumentParser.py";
    exec("python $script humidity 2>&1", $out1, $status1);

    $servername = "localhost";
    $username = "fynn";
    $password = "miloandsprinkles";
    $dbname = "pisens";
    $conn = new mysqli($servername, $username, $password, $dbname);
    if ($conn->connect_error) {
        die("Connection failed: " . $conn->connect_error);
    }
    $sql = "INSERT INTO humidity (value) VALUES (" . $out1[0] . ")";
    $conn->query($sql);
    $conn->close();
}

// Save Pressure
if (array_key_exists('save_pressure', $_POST)) {
    button3();
}
function button3() {
    $script = __DIR__ . DIRECTORY_SEPARATOR . "PiSENS/argumentParser.py";
    exec("python $script pressure 2>&1", $out2, $status2);

    $servername = "localhost";
    $username = "fynn";
    $password = "miloandsprinkles";
    $dbname = "pisens";
    $conn = new mysqli($servername, $username, $password, $dbname);
    if ($conn->connect_error) {
        die("Connection failed: " . $conn->connect_error);
    }
    $sql = "INSERT INTO pressure (value) VALUES (" . $out2[0] . ")";
    $conn->query($sql);
    $conn->close();
}


$response = file_get_contents('https://api.open-meteo.com/v1/forecast?latitude=-36.848461,-41.2865,-45.8788,-43.5321&longitude=174.763336,174.77762,170.5028,172.6362&current=temperature_2m,relative_humidity_2m,surface_pressure,apparent_temperature');
$response = json_decode($response);

$auckland = $response[0]->current;
$wellington = $response[1]->current;
$dunedin = $response[2]->current;
$christchurch = $response[3]->current;
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
    <meta http-equiv="X-UA-Compatible" content="ie=edge"/>
    <title>PiSENS Weather App</title>
    <link rel="stylesheet" href="styles.css">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>

<?php
exec('pkill -f TrendLineAnimation.py');
exec('pkill -f Flame.py');
exec('pkill -f RainStorm.py');
exec('/usr/bin/python3 /var/www/html/LEDscripts/HomePage.py > /dev/null 2>&1 &');
?>

<div>
    <div class="row">
        <div class="col-sm-2">
            <ul class="nav flex-column">
                <li class="nav-item"><a class="nav-link" href="/">Home Page</a></li>
                <li class="nav-item"><a class="nav-link" href="/temperature.php">Temperature History</a></li>
                <li class="nav-item"><a class="nav-link" href="/humidity.php">Humidity History</a></li>
                <li class="nav-item"><a class="nav-link" href="/pressure.php">Pressure History</a></li>
            </ul>
        </div>

        <div class="col-sm-10">
            <h1 class="text-center">PiSENS: Pi Interactive Sensing Environment Notification System</h1>

            <div class="container text-center">

                <!-- Row 1: Temperature & Humidity -->
                <div class="row">
                    <!-- Temperature -->
                    <div class="col-md-6 col-12">
                        <div class="readingCards card">
                            <div class="card-body">
                                <h5 class="card-title">Temperature</h5>
                                <div class="card">
                                    <ul class="list-group list-group-flush">
                                        <li class="list-group-item text-left">
                                            Local (RPi SenseHat): <?php echo $out[0] . " &deg;C"; ?>
                                        </li>
                                        <li class="list-group-item">Auckland: <?php echo $auckland->temperature_2m . " &deg;C"; ?>, Feels Like: <?php echo $auckland->apparent_temperature . " &deg;C"; ?></li>
                                        <li class="list-group-item">Wellington: <?php echo $wellington->temperature_2m . " &deg;C"; ?>, Feels Like: <?php echo $wellington->apparent_temperature . " &deg;C"; ?></li>
                                        <li class="list-group-item">Dunedin: <?php echo $dunedin->temperature_2m . " &deg;C"; ?>, Feels Like: <?php echo $dunedin->apparent_temperature . " &deg;C"; ?></li>
                                        <li class="list-group-item">Christchurch: <?php echo $christchurch->temperature_2m . " &deg;C"; ?>, Feels Like: <?php echo $christchurch->apparent_temperature . " &deg;C"; ?></li>
                                    </ul>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Humidity -->
                    <div class="col-md-6 col-12">
                        <div class="readingCards card">
                            <div class="card-body">
                                <h5 class="card-title">Humidity</h5>
                                <div class="card">
                                    <ul class="list-group list-group-flush">
                                        <li class="list-group-item text-left">Local (RPi SenseHat): <?php echo $out1[0] . " %"; ?></li>
                                        <li class="list-group-item">Auckland: <?php echo $auckland->relative_humidity_2m . " %"; ?></li>
                                        <li class="list-group-item">Wellington: <?php echo $wellington->relative_humidity_2m . " %"; ?></li>
                                        <li class="list-group-item">Dunedin: <?php echo $dunedin->relative_humidity_2m . " %"; ?></li>
                                        <li class="list-group-item">Christchurch: <?php echo $christchurch->relative_humidity_2m . " %"; ?></li>
                                    </ul>
                                </div>
                            </div>
                        </div>
                    </div>
                </div><!-- /row -->

                <!-- Row 2: Forecast & Pressure -->
                <div class="row mt-4">
                    <div class="col-md-6 col-12">
                        <div class="readingCards card">
                            <div class="card-body">
                                <h5 class="card-title">Forecast</h5>
                                <div class="card">
                                    <div class="card-body">Coming soon...</div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Pressure -->
                    <div class="col-md-6 col-12">
                        <div class="readingCards card">
                            <div class="card-body">
                                <h5 class="card-title">Pressure</h5>
                                <div class="card">
                                    <ul class="list-group list-group-flush">
                                        <li class="list-group-item text-left">Local (RPi SenseHat): <?php echo $out2[0] . " kPa"; ?></li>
                                        <li class="list-group-item">Auckland: <?php echo $auckland->surface_pressure . " kPa"; ?></li>
                                        <li class="list-group-item">Wellington: <?php echo $wellington->surface_pressure . " kPa"; ?></li>
                                        <li class="list-group-item">Dunedin: <?php echo $dunedin->surface_pressure . " kPa"; ?></li>
                                        <li class="list-group-item">Christchurch: <?php echo $christchurch->surface_pressure . " kPa"; ?></li>
                                    </ul>
                                </div>
                            </div>
                        </div>
                    </div>
                </div><!-- /row -->

                <!-- Save Buttons -->
                <div class="mt-4 d-flex justify-content-center gap-3">
                    <form method="POST">
                        <button class="btn btn-primary btn-lg" type="submit" name="save_button" value="1">Save Local Temperature</button>
                    </form>
                    <form method="POST">
                        <button class="btn btn-primary btn-lg" type="submit" name="save_humidity" value="1">Save Local Humidity</button>
                    </form>
                    <form method="POST">
                        <button class="btn btn-primary btn-lg" type="submit" name="save_pressure" value="1">Save Local Pressure</button>
                    </form>
                </div>

            </div><!-- /.container -->
        </div>
    </div>
</div>

<script src="index.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>


