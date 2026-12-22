# Campus-Library-Manager

## Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because every library item must provide its own late-fee calculation, while the parent class cannot choose a rate for all item types. If `DVD` does not implement `late_fee()`, Python treats `DVD` as abstract too and raises a `TypeError` when code tries to create a DVD.

## What happens when you read `item.__available` from outside the class, and why use `is_available()`?

Reading `item.__available` from outside the class raises `AttributeError` because Python name-mangles this private attribute. `is_available()` provides a supported way to check the state without exposing direct access to the internal field.

## What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class attribute shared by every library item, so it tracks how many item objects have been created. `self.title` is an instance attribute, so each object stores its own title.
