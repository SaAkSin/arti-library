declare namespace JSX {
    interface Element { rendered: true }
    type ElementType = (props: { shard: number }) => string;
}
const Tile = (props: { shard: number }) => String(props.shard);
const view = <Tile shard={6} />;
