// Código generado automáticamente. No editar.
namespace myTiles {
    //% fixedInstance jres blockIdentity=images._tile
    export const transparency16 = image.ofBuffer(hex``);
    //% fixedInstance jres blockIdentity=images._tile
    export const tile1 = image.ofBuffer(hex``);
    //% fixedInstance jres blockIdentity=images._tile
    export const tile2 = image.ofBuffer(hex``);
    //% fixedInstance jres blockIdentity=images._tile
    export const tile3 = image.ofBuffer(hex``);
    //% fixedInstance jres blockIdentity=images._tile
    export const tile4 = image.ofBuffer(hex``);
    //% fixedInstance jres blockIdentity=images._tile
    export const tile5 = image.ofBuffer(hex``);
    //% fixedInstance jres blockIdentity=images._tile
    export const tile6 = image.ofBuffer(hex``);
    //% fixedInstance jres blockIdentity=images._tile
    export const tile7 = image.ofBuffer(hex``);
    //% fixedInstance jres blockIdentity=images._tile
    export const tile8 = image.ofBuffer(hex``);
    //% fixedInstance jres blockIdentity=images._tile
    export const tile9 = image.ofBuffer(hex``);

    helpers._registerFactory("tilemap", function(name: string) {
        switch(helpers.stringTrim(name)) {
            case "Dia":
            case "nivel2":return tiles.createTilemap(hex`1800180002020202020202020202020202020202020202020202020202020101010101010102010102020202020202020202020202020101010101010101010102020202020202010101020202020101010101010101010102020202020202010101020202020202020201010101010202020202050303030402020202020202020202020201020202020202060b0b0b0702020202020202020202020202020202020202060b0b0b0702020202020202020202020202020202020202060b0b0b07020202010202020202020202020202020101020a09090908020202010202020202020202020201010101010202020202020202010102020202020202020101010101020202020202020202010102020202020202010101010102020202020202020202010101020202020202010101010102020202020202020202010101010202020202010101010102020202020202020202010101010202020202010202020202020202020202020202010101010202020202020202020202020202020202020202020202020202020202020202020202020202020101020202020202020202020202020202020202020201010101010202020202020201010101010202020202020201010101010202020202020201010101010101020202020202010101020202020202020201010101010101020202020202010202020202020202020201010101010101020202020202020202020202020202020202010101010102020202020202020202020202020202020202020202020202020202020202020202020202`, img`
........................
........................
........................
........................
.................222....
.................222....
.................222....
........................
........................
........................
........................
........................
........................
........................
........................
........................
........................
........................
........................
........................
........................
........................
........................
........................
`, [myTiles.transparency16,sprites.castle.tileGrass2,sprites.castle.tileGrass3,sprites.castle.tilePath2,sprites.castle.tilePath3,sprites.castle.tilePath1,sprites.castle.tilePath4,sprites.castle.tilePath6,sprites.castle.tilePath9,sprites.castle.tilePath8,sprites.castle.tilePath7,sprites.castle.tilePath5], TileScale.Sixteen);
            case "casa":
            case "nivel3":return tiles.createTilemap(hex`0a00080005050501010101010106060a0101010101010106010101010103050505050101010101010101010101070101010108080803030907010101010101010107010101010104010106010106020205050505`, img`
2 2 2 . . . . . . 2 
2 2 . . . . . . . 2 
. . . 2 . 2 2 2 2 2 
. . . . . . . . . . 
. 2 . . . . 2 2 2 2 
2 2 2 . . . . . . . 
. 2 . . . . . 2 . . 
2 . . 2 . . 2 2 2 2 
`, [myTiles.transparency16,sprites.dungeon.floorLight2,myTiles.tile1,myTiles.tile2,myTiles.tile3,myTiles.tile4,myTiles.tile5,myTiles.tile6,myTiles.tile7,myTiles.tile8,myTiles.tile9], TileScale.Sixteen);
        }
        return null;
    })

    helpers._registerFactory("tile", function(name: string) {
        switch(helpers.stringTrim(name)) {
            case "transparency16":return transparency16;
            case "alfombra-0-0":
            case "tile1":return tile1;
            case "lampara-0-0":
            case "tile2":return tile2;
            case "tele-0-0":
            case "tile3":return tile3;
            case "estanteria-0-0":
            case "tile4":return tile4;
            case "planta-0-0":
            case "tile5":return tile5;
            case "silla-0-0":
            case "tile6":return tile6;
            case "sofa-0-0":
            case "tile7":return tile7;
            case "mesa-0-0":
            case "tile8":return tile8;
            case "cama-0-0":
            case "tile9":return tile9;
        }
        return null;
    })

}
// Código generado automáticamente. No editar.
