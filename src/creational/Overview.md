## When to use

### 1. When your code should work with objects whose exact types are not known beforehand
Factory Method is useful when the core business logic should stay independent from concrete product classes.

For example, in a logistics application, the main workflow may work with a generic `Transport` interface. At first, the system may use `CarTransport`, but later you may want to add `ShipTransport`. With Factory Method, you can extend the system without changing the main business logic. The common logic stays in one place, while object creation details are moved to concrete creator classes.

### 2. When you want to give users of a framework or library a way to extend internal components
Factory Method is a common way to let users customize parts of a framework by overriding object creation.

For example, imagine a UI framework that creates standard rectangular buttons. If a developer wants the framework to create round buttons instead, they can define a `RoundButton` class and subclass the framework base class, overriding something like `create_button()` to return the new button type. Then the custom framework subclass can be used instead of the default one.

### 3. When you want to centralize object creation and make it easier to customize or extend later
Factory Method is useful when object creation may become more complex over time, and you do not want that logic scattered across the codebase.

The factory method can serve as a single place where creation logic is defined. Later, this place can be extended with additional behavior such as configuration, validation, logging, caching, or reusing existing objects if needed. However, resource reuse is not the main purpose of Factory Method itself — it is only a possible extension of the creation process.