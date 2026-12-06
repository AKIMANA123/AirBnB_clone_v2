#!/usr/bin/python3
"""Command interpreter for AirBnB_clone_v2."""
import cmd
import re
import shlex
from models import storage
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


CLASSES = {
    "BaseModel": BaseModel,
    "User": User,
    "State": State,
    "City": City,
    "Amenity": Amenity,
    "Place": Place,
    "Review": Review,
}


def _parse_value(raw_val):
    """Parse raw parameter value into str, float, int, or None if invalid."""
    if raw_val.startswith('"') and raw_val.endswith('"') and len(raw_val) >= 2:
        inner = raw_val[1:-1]
        # Replace unescaped underscores with spaces, preserve escaped \"
        result = []
        i = 0
        while i < len(inner):
            if inner[i] == "\\" and i + 1 < len(inner):
                if inner[i + 1] == '"':
                    result.append('"')
                elif inner[i + 1] == "_":
                    result.append("_")
                else:
                    result.append(inner[i + 1])
                i += 2
            elif inner[i] == "_":
                result.append(" ")
                i += 1
            else:
                result.append(inner[i])
                i += 1
        return "".join(result)

    if re.fullmatch(r"-?\d+\.\d+", raw_val):
        try:
            return float(raw_val)
        except ValueError:
            return None

    if re.fullmatch(r"-?\d+", raw_val):
        try:
            return int(raw_val)
        except ValueError:
            return None

    return None


class HBNBCommand(cmd.Cmd):
    """HBNB command processor."""

    prompt = "(hbnb) "

    def emptyline(self):
        """Do nothing on empty line."""
        pass

    def do_EOF(self, arg):
        """Exit on EOF."""
        print()
        return True

    def do_quit(self, arg):
        """Quit command to exit the program."""
        return True

    def do_create(self, arg):
        """Create a new instance of a class with optional key=value params."""
        if not arg:
            print("** class name missing **")
            return

        try:
            tokens = shlex.split(arg, posix=False)
        except ValueError:
            tokens = arg.split()

        class_name = tokens[0]
        if class_name not in CLASSES:
            print("** class doesn't exist **")
            return

        kwargs = {}
        for param in tokens[1:]:
            if "=" not in param:
                continue
            key, raw_val = param.split("=", 1)
            if not key or not raw_val:
                continue
            parsed_val = _parse_value(raw_val)
            if parsed_val is not None:
                kwargs[key] = parsed_val

        instance = CLASSES[class_name](**kwargs)
        instance.save()
        print(instance.id)

    def do_show(self, arg):
        """Show string representation of an instance."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = f"{args[0]}.{args[1]}"
        objs = storage.all(CLASSES[args[0]])
        if key not in objs:
            print("** no instance found **")
            return
        print(objs[key])

    def do_destroy(self, arg):
        """Destroy an instance based on class name and id."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = f"{args[0]}.{args[1]}"
        objs = storage.all(CLASSES[args[0]])
        if key not in objs:
            print("** no instance found **")
            return
        storage.delete(objs[key])
        storage.save()

    def do_all(self, arg):
        """Print string representations of all instances."""
        args = arg.split()
        if not args:
            objs = storage.all()
        else:
            if args[0] not in CLASSES:
                print("** class doesn't exist **")
                return
            objs = storage.all(CLASSES[args[0]])
        print([str(obj) for obj in objs.values()])

    def do_update(self, arg):
        """Update an instance attribute."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = f"{args[0]}.{args[1]}"
        objs = storage.all(CLASSES[args[0]])
        if key not in objs:
            print("** no instance found **")
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return

        obj = objs[key]
        attr_name = args[2]
        raw_val = args[3]
        parsed_val = _parse_value(raw_val)
        val = parsed_val if parsed_val is not None else raw_val.strip('"')
        if attr_name not in ("id", "created_at", "updated_at"):
            setattr(obj, attr_name, val)
            obj.save()


if __name__ == "__main__":
    HBNBCommand().cmdloop()
