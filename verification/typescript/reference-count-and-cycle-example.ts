type Station = { label: string; peer?: Station };

function linkStations(): Station {
    const east: Station = { label: "동쪽" };
    const west: Station = { label: "서쪽" };
    east.peer = west;
    west.peer = east;
    return east;
}

let root: Station | null = linkStations();
console.log("순환 확인:", root.peer?.peer === root);
root = null;
console.log("직접 참조 제거:", root === null);
