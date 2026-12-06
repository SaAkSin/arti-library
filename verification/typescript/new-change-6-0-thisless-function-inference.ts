declare function catalog<T>(hooks: { map: (value: T) => number, produce: () => T }): void;
catalog({ map: value => value.length, produce() { return "예약"; } });
