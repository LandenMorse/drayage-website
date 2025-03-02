
function getMonthName(monthNumber) {
    return moment().month(monthNumber - 1).format("MMMM"); // 'MMMM' gives full month name
}
function getMonthNumber(monthName) {
    return moment().month(monthName).format("MM"); // 'MM' gives 05 format
}
async function generate_holiday_div(month, year, container) {
        const data = await get_holidays_from_month(month, year);
        container.empty();
        if (data.length === 0) {
            container.append($(`
<div class="d-flex justify-content-center align-items-center border-bottom border-danger rounded my-3 shadow" style="height: 25vh;">
    <h3>No upcoming holidays in ${getMonthName(month)}.</h3>
</div>
`))
        } else {
            data.forEach(holiday => {
                generate_holiday_element(container, holiday);
            });
        }
}
function generate_holiday_element(container, holiday) {
    let holidayDiv = $(`
        <div class="container border-bottom border-danger rounded my-3 shadow">
            <div class="row">
                <div class="col-md-8">
                    <h3 class="text-danger">${moment(holiday.date).format("dddd MMMM D, YYYY").toUpperCase()}</h3>
                    <h3 class="fw-bold text-uppercase">${holiday.name}</h3>
                    <p><b>Acme Drayage Office</b> - ${holiday.acme_drayage_hours}</p>
                    <br>
                    <div style="line-height: 0.5em;">
                        <h4><u>Port of Oakland Terminals:</u></h4>
                        <p><b>Everport</b> - ${holiday.everport_hours}</p>
                        <p><b>Matson</b> - ${holiday.matson_hours}</p>
                        <p><b>SSA</b> - ${holiday.ssa_hours}</p>
                        <p><b>Trapac</b> - ${holiday.trapac_hours}</p>
                        <p><b>BNSF OIG</b> - ${holiday.bnsf_hours}</p>
                        <p><b>UPRR</b> - ${holiday.uprr_hours}</p>
                    </div>
                </div>
                <div class="col-md-4">
                    ${holiday.image_url ? `<img class="img-fluid my-2" src="${holiday.image_url}" alt="">` : ""}
                </div>
            </div>
        </div>
    `);

    container.append(holidayDiv);
}
const generate_month_list = (current_month) => {
    let months = [];
    for (let i = 0; i < 12; i++) {
        months.push(current_month + i);
    }
    return months;
}
async function get_holidays_from_month(month, year) {
    try {
        if (month>12) {
            month-=12;
            year++;
        }
        let response = await fetch(`/api/holidays/?month=${month}&year=${year}`);
        return await response.json();
    } catch (error) {
        console.error(error);
        return null;
    }
}

current_month = parseInt(moment().format("MM"));
current_year = moment().format("YYYY");
months = generate_month_list(current_month);
let container=$( "#holiday-container" );

$(document).ready(async function () {
    months.forEach(month => {
        $('#month-selector').append('<button class="btn btn-outline-danger month px-2 py-1 m-1" data-month="' + month + '">' + getMonthName(month) + '</button>');
    })

    await generate_holiday_div(current_month, current_year, container);
    $('.month').click(async function () {
        await generate_holiday_div($(this).data('month'), current_year, container);
    })
})

