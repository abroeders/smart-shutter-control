# Documentation

Smart Shutter Control is a Home Assistant integration that moves your roller shutters by the sun, the heat,
the weather and the time of day, and leaves them alone when you move them by hand.

![A dashboard with the card for all shutters and two single shutters](images/dashboard-light.png#gh-light-mode-only)
![A dashboard with the card for all shutters and two single shutters](images/dashboard-dark.png#gh-dark-mode-only)

| ![The card of a venetian blind, slats open and closed](images/card-blind-open.png) | ![The card of a venetian blind, slats open and closed](images/card-blind-closed.png) |
|---|---|

*A venetian blind in the card: slats open and slats closed.*

| Page | What |
|---|---|
| [Installation](installation.md) | HACS, the base controller, adding shutters |
| [Configuration](configuration.md) | every setting of the base controller and of a shutter, with its default and effect |
| [Calibration](calibration.md) | making 50 % mean half way down the window |
| [Entities](entities.md) | what each entity shows or does |
| [How it works](how-it-works.md) | rules and priorities, sun geometry, clouds, manual operation, storm, frost, winter |
| [The card](card.md) | the Lovelace card |
| [FAQ and troubleshooting](faq.md) | common questions and problems |
| [Architecture](architecture.md) | code structure with UML diagrams, for developers |
| [Designs](design/) | the design of each feature, as approved before it was built |

## Support the development

Smart Shutter Control is free and open source, and it is built in spare time. Every release takes many hours:
new features, fixes for problems you report, testing against each new Home Assistant version, and this
documentation with its examples and screenshots. Next to the time there are real costs: shutter motors,
sensors and a test installation to try every change on before it reaches your house, and the tools to build
and test it.

If the integration keeps your house cool in summer and warm in winter, please consider buying me a coffee.
Your support lets me keep developing it actively. Thank you!

<a href="https://www.buymeacoffee.com/abroeders"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy me a coffee" height="50"></a>
