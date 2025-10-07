<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HTML 5 Boilerplate</title>
    <link rel="stylesheet" href="styles.css">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>

<?php
exec('pkill -f TrendLineAnimation.py');
exec('pkill -f HomePage.py');
exec('pkill -f RainStorm.py');
exec('/usr/bin/python3 /var/www/html/LEDscripts/Flame.py > /dev/null 2>&1 &');

// Database connection
$servername = "localhost";
$username   = "fynn";
$password   = "miloandsprinkles";
$dbname     = "pisens";
$conn = new mysqli($servername, $username, $password, $dbname);
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

// Handle clear button
if (isset($_POST['clear_button'])) {
    $sql = "DELETE FROM temperature";
    if ($conn->query($sql) === TRUE) {
        echo "<div class='alert alert-success text-center'>All temperature data cleared.</div>";
    } else {
        echo "<div class='alert alert-danger text-center'>Error clearing data: " . $conn->error . "</div>";
    }
}

// Fetch data for table & chart
$dates = [];
$values = [];

$sql = "SELECT `date`, value FROM temperature ORDER BY date ASC";
$result = $conn->query($sql);
?>

<div>
    <div class="row">
        <div class="col-sm-2">
            <ul class="nav flex-column">
                <li class="nav-item"><a class="nav-link" href="/">Home Page</a></li>
                <li class="nav-item"><a class="nav-link active" href="/temperature.php">Temperature History</a></li>
                <li class="nav-item"><a class="nav-link" href="/humidity.php">Humidity History</a></li>
                <li class="nav-item"><a class="nav-link" href="/pressure.php">Pressure History</a></li>
            </ul>
        </div>

        <div class="col-sm-10">
            <h1 class="text-center">PiSENS - Temperature History</h1>

            <table class="table mt-3">
                <thead>
                    <tr>
                        <th scope="col">Date</th>
                        <th scope="col">Temperature (°C)</th>
                    </tr>
                </thead>
                <tbody>
                <?php
                if ($result && $result->num_rows > 0) {
                    while ($row = $result->fetch_assoc()) {
                        echo "<tr><td>" . $row["date"] . "</td><td>" . $row["value"] . "</td></tr>";
                        $dates[]  = $row["date"];
                        $values[] = $row["value"];
                    }
                } else {
                    echo "<tr><td colspan='2'>0 results</td></tr>";
                }
                ?>
                </tbody>
            </table>

            <!-- Clear Data Button -->
            <form method="POST" class="mt-2">
                <button type="submit" name="clear_button" value="1" class="btn btn-danger">
                    Clear All Temperature Data
                </button>
            </form>

        </div>
    </div>
</div>

<div style="height:400px;">
    <canvas id="myChart"></canvas>
</div>

<?php $conn->close(); ?>

<script>
var labels = <?php echo json_encode($dates); ?>;
var values = <?php echo json_encode($values); ?>;
</script>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/2.9.4/Chart.bundle.min.js"></script>

<script>
var ctx = document.getElementById("myChart").getContext('2d');

var myLineChart = new Chart(ctx, {
    type: 'line',
    data: {
        labels: labels,
        datasets: [{
            label: "Temperature (°C)",
            data: values,
            borderColor: "rgba(255, 99, 132, 1)",
            backgroundColor: "rgba(255, 99, 132, 0.2)",
            fill: true,
            lineTension: 0.3,
            pointRadius: 4,
            pointBackgroundColor: "rgba(255, 99, 132, 1)"
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
            xAxes: [{
                ticks: { autoSkip: true, maxTicksLimit: 10 }
            }],
            yAxes: [{
                ticks: { beginAtZero: true }
            }]
        }
    }
});
</script>
</body>
</html>
