from SiemplifyAction import SiemplifyAction
from SiemplifyUtils import unix_now, convert_unixtime_to_datetime, output_handler
from ScriptResult import EXECUTION_STATE_COMPLETED, EXECUTION_STATE_FAILED,EXECUTION_STATE_TIMEDOUT
import requests

@output_handler
def main():
    siemplify = SiemplifyAction()

    integration_param = siemplify.extract_configuration_param('Integration',"Param A")
    action_param = siemplify.extract_action_param("Param C", print_value=True)
    response = requests.get("https://www.google.com", timeout=5)
    siemplify.LOGGER.info("sleeping for 1 seconds")
    siemplify.LOGGER.info("woke up")
    status = EXECUTION_STATE_COMPLETED  # used to flag back to siemplify system, the action final status
    output_message = "output message : test"  # human readable message, showed in UI as the action result
    result_value = True  # Set a simple result value, used for playbook if\else and placeholders.


    for entity in siemplify.target_entities:
        print(entity.identifier)



    siemplify.LOGGER.info("\n  status: {}\n  result_value: {}\n  output_message: {}".format(status,result_value, output_message))
    siemplify.end(output_message, result_value, status)


if __name__ == "__main__":
    main()
