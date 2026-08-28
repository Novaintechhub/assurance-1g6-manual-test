function unsafeEval(input) {
  return eval(input);
}

const { exec } = require("child_process");

function unsafeCommand(command) {
  exec(command);
}

module.exports = {
  unsafeEval,
  unsafeCommand
};
