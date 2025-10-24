export async function form_fetch(query, form_element, output_element) {
    fetch(query, {
        method: "POST",
        body: new FormData(form_element)
    }).then(result => result.text()).then(
        data => {
            send_message(output_element, data);
        }
    )
}


export async function set_table_data(filter_type, table_data_dom) {
    const response = await fetch('/filter?type=' + filter_type);
    table_data_dom.innerHTML = await response.text();
}


export function send_message(message_element, message) {
    message_element.classList.remove('slideInTop', 'slideOutTop', 'hide');
    message_element.classList.add('visible');

    message_element.innerHTML = message;
    message_element.classList.add('slideInTop');

    setTimeout(() => {
        message_element.classList.remove('slideInTop');
        message_element.classList.add('slideOutTop');

        message_element.addEventListener('animationend', function() {
            message_element.classList.add('hide');
            message_element.classList.remove('visible');
        }, {once: true});
    }, 3000);
}