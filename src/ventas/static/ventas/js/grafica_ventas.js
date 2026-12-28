$(document).ready(function () {
    const canvas = document.getElementById("salesChart");
    const url = canvas.dataset.url;

    // Obtener los datos de ventas con Ajax
    $.ajax({
        url: url,
        method: "GET",
        dataType: "json",

        success: function (response) {

            // Crear la gráfica de ventas
            new Chart(canvas, {
                type: "bar",
                data: {
                    labels: response.labels,
                    datasets: [{
                        label: "Ventas (MXN)",
                        data: response.data,
                        backgroundColor: "#166534",
                        borderColor: "#14532D",
                        borderWidth: 1,
                        borderRadius: 5
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    scales: {
                        y: {
                            beginAtZero: true,
                            ticks: {
                                callback: function (value) {
                                    return "$" + value;
                                }
                            }
                        }
                    }
                }
            });
        },

        error: function () {
            $("#mensaje-error").text(
                "No se pudieron cargar los datos de ventas."
            );
        }
    });
});