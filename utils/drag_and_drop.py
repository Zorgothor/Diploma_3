DRAG_AND_DROP_SCRIPT = """
const source = arguments[0];
const target = arguments[1];
const dataTransfer = new DataTransfer();

for (const [eventType, element] of [
    ['dragstart', source],
    ['dragenter', target],
    ['dragover', target],
    ['drop', target],
    ['dragend', source],
]) {
    element.dispatchEvent(
        new DragEvent(eventType, {
            bubbles: true,
            cancelable: true,
            dataTransfer: dataTransfer,
        })
    );
}
"""


def drag_and_drop(driver, source, target) -> None:
    """Перетаскивает элемент source на target через нативные DragEvent."""
    driver.execute_script(DRAG_AND_DROP_SCRIPT, source, target)
