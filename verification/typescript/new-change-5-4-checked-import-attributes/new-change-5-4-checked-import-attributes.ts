declare global {
    interface ImportAttributes { mode?: "catalog" }
}
import "./sheet.js" with { mode: "draft" };
