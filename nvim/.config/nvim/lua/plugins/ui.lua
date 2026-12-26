local colorscheme = "catppuccin" -- single source of truth

-- Diff backgrounds are blended toward the palette background so syntax colors
-- stay readable. The same alpha produces different contrast per palette, so
-- these values are calibrated against each theme's own background.
local diff_alpha = {
    catppuccin = {
        dark = { line_insert = 0.09, line_delete = 0.11, text = 0.14 },
        light = { line_insert = 0.14, line_delete = 0.09, text = 0.20 },
    },
    onedark = {
        dark = { line_insert = 0.10, line_delete = 0.15, text = 0.15 },
        light = { line_insert = 0.15, line_delete = 0.13, text = 0.23 },
    },
    kanagawa = {
        dark = { line_insert = 0.05, line_delete = 0.07, text = 0.10 },
        light = { line_insert = 0.20, line_delete = 0.16, text = 0.30 },
    },
}

-- Palette background luminance, used to pick the matching diff alpha set.
local function is_light_color(hex)
    local r = tonumber(hex:sub(2, 3), 16) / 255
    local g = tonumber(hex:sub(4, 5), 16) / 255
    local b = tonumber(hex:sub(6, 7), 16) / 255

    return 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.5
end

local themes = {
    {
        id = "rose-pine",
        name = "rose-pine",
        plugin = "rose-pine/neovim",
        scheme = "rose-pine",
        setup = function()
            require("rose-pine").setup({
                transparent_background = true,
                variant = "auto",
                dark_variant = "moon",
            })
        end,
    },
    {
        id = "catppuccin",
        name = "catppuccin",
        plugin = "catppuccin/nvim",
        scheme = "catppuccin",
        setup = function()
            require("catppuccin").setup({
                flavour = "auto", -- latte, frappe, macchiato, mocha
                background = {    -- :h background
                    light = "latte",
                    dark = "mocha",
                },
                transparent_background = true,
                term_colors = true,
                default_integrations = true,
                custom_highlights = function(colors)
                    local blend = require("catppuccin.utils.colors").blend
                    local intensity = 0.35
                    local diff = diff_alpha.catppuccin[is_light_color(colors.base) and "light" or "dark"]

                    return {
                        RainbowIndentRed = { fg = blend(colors.red, colors.base, intensity) },
                        RainbowIndentYellow = { fg = blend(colors.yellow, colors.base, intensity) },
                        RainbowIndentBlue = { fg = blend(colors.blue, colors.base, intensity) },
                        RainbowIndentOrange = { fg = blend(colors.peach, colors.base, intensity) },
                        RainbowIndentGreen = { fg = blend(colors.green, colors.base, intensity) },
                        RainbowIndentViolet = { fg = blend(colors.mauve, colors.base, intensity) },
                        RainbowIndentCyan = { fg = blend(colors.teal, colors.base, intensity) },

                        DiffAdd = { bg = blend(colors.green, colors.base, diff.line_insert) },
                        DiffDelete = { bg = blend(colors.red, colors.base, diff.line_delete) },
                        DiffText = { bg = blend(colors.blue, colors.base, diff.text) },
                    }
                end,
                integrations = {
                    gitsigns = true,
                    mini = { enabled = true },
                    noice = true,
                    nvim_surround = true,
                    rainbow_delimiters = true,
                    snacks = { enabled = true },
                    treesitter = true,
                    which_key = true,
                },
            })
        end,
    },
    {
        id = "onedark",
        name = "onedark.nvim",
        plugin = "navarasu/onedark.nvim",
        scheme = "onedark",
        setup = function()
            local colors = require('onedark.palette')[vim.o.background]
            local blend = require('onedark.util').blend
            local intensity = 0.35
            local diff = diff_alpha.onedark[vim.o.background == "light" and "light" or "dark"]

            require('onedark').setup {
                style = 'dark',
                transparent = true,
                highlights = {
                    RainbowIndentRed = { fg = blend(colors.red, colors.bg0, intensity) },
                    RainbowIndentYellow = { fg = blend(colors.yellow, colors.bg0, intensity) },
                    RainbowIndentBlue = { fg = blend(colors.blue, colors.bg0, intensity) },
                    RainbowIndentOrange = { fg = blend(colors.orange, colors.bg0, intensity) },
                    RainbowIndentGreen = { fg = blend(colors.green, colors.bg0, intensity) },
                    RainbowIndentViolet = { fg = blend(colors.purple, colors.bg0, intensity) },
                    RainbowIndentCyan = { fg = blend(colors.cyan, colors.bg0, intensity) },

                    DiffAdd = { bg = blend(colors.green, colors.bg0, diff.line_insert) },
                    DiffDelete = { bg = blend(colors.red, colors.bg0, diff.line_delete) },
                    DiffText = { bg = blend(colors.blue, colors.bg0, diff.text) },
                },
            }
        end,
    },
    {
        id = "kanagawa",
        name = "kanagawa.nvim",
        plugin = "rebelot/kanagawa.nvim",
        scheme = "kanagawa",
        setup = function()
            -- Step 1: Blend against the palette even when the editor is transparent.
            local color = require("kanagawa.lib.color")

            -- Step 2: Recompute highlights whenever the active variant changes.
            require("kanagawa").setup({
                transparent = true,
                overrides = function(colors)
                    local theme = colors.theme
                    local bg = theme.ui.bg
                    local intensity = 0.35
                    local diff = diff_alpha.kanagawa[is_light_color(bg) and "light" or "dark"]

                    local function blend(fg, alpha)
                        return color(bg):blend(fg, alpha):to_hex()
                    end

                    return {
                        RainbowIndentRed = { fg = blend(theme.diag.error, intensity) },
                        RainbowIndentYellow = { fg = blend(theme.diag.warning, intensity) },
                        RainbowIndentBlue = { fg = blend(theme.syn.fun, intensity) },
                        RainbowIndentOrange = { fg = blend(theme.syn.constant, intensity) },
                        RainbowIndentGreen = { fg = blend(theme.syn.string, intensity) },
                        RainbowIndentViolet = { fg = blend(theme.syn.keyword, intensity) },
                        RainbowIndentCyan = { fg = blend(theme.syn.type, intensity) },

                        DiffAdd = { bg = blend(theme.vcs.added, diff.line_insert) },
                        DiffDelete = { bg = blend(theme.vcs.removed, diff.line_delete) },
                        DiffText = { bg = blend(theme.syn.fun, diff.text) },
                    }
                end,
            })
        end,
    },
    {
        id = "tokyonight",
        name = "tokyonight.nvim",
        plugin = "folke/tokyonight.nvim",
        scheme = "tokyonight",
        setup = function()
            local blend = require("tokyonight.util").blend

            require("tokyonight").setup({
                style = "moon",
                transparent=true,
                on_highlights = function(hl, colors)
                    local intensity = 0.35

                    hl.RainbowIndentRed = { fg = blend(colors.red, intensity, colors.bg) }
                    hl.RainbowIndentYellow = { fg = blend(colors.yellow, intensity, colors.bg) }
                    hl.RainbowIndentBlue = { fg = blend(colors.blue, intensity, colors.bg) }
                    hl.RainbowIndentOrange = { fg = blend(colors.orange, intensity, colors.bg) }
                    hl.RainbowIndentGreen = { fg = blend(colors.green, intensity, colors.bg) }
                    hl.RainbowIndentViolet = { fg = blend(colors.purple, intensity, colors.bg) }
                    hl.RainbowIndentCyan = { fg = blend(colors.cyan, intensity, colors.bg) }

                    -- Blend diff backgrounds further toward the palette
                    -- background so syntax colors stay readable; codediff.nvim
                    -- derives its CodeDiff* groups from these.
                    -- green2 and red1 differ in luminance, so they need
                    -- different alphas to land at the same perceived contrast.
                    local diff_add_line = 0.12
                    local diff_delete_line = 0.24
                    local diff_text = 0.45

                    local diff_add = blend(colors.green2, diff_add_line, colors.bg)
                    local diff_delete = blend(colors.red1, diff_delete_line, colors.bg)

                    hl.DiffAdd = { bg = diff_add }
                    hl.DiffDelete = { bg = diff_delete }
                    hl.DiffText = { bg = blend(colors.blue7, diff_text, colors.bg) }

                    -- Patch-file groups use the raw diff blends, so mirror the
                    -- reduced alpha to keep every diff view on the same tone.
                    hl.diffAdded = { bg = diff_add, fg = colors.git.add }
                    hl.diffRemoved = { bg = diff_delete, fg = colors.git.delete }
                end,
            })
        end,
    },
}

local theme_specs = {}
for _, theme in ipairs(themes) do
    theme_specs[#theme_specs + 1] = {
        theme.plugin,
        name = theme.name,
        lazy = false,
        -- Load the selected theme before other startup plugins so their
        -- configuration sees the active colorscheme.
        priority = theme.id == colorscheme and 1000 or 999,
        config = function()
            theme.setup()

            if theme.id == colorscheme then
                vim.cmd.colorscheme(theme.scheme)
            end
        end,
    }
end

return {
    {
        "petertriho/nvim-scrollbar",
        dependencies = {
            "lewis6991/gitsigns.nvim",
            "kevinhwang91/nvim-hlslens",
        },
        event = "BufRead",
        config = function()
            require("scrollbar").setup({
            })
        end
    },
    {
        "folke/noice.nvim",
        -- event = "VeryLazy",
        dependencies = {
            -- if you lazy-load any plugin below, make sure to add proper `module="..."` entries
            "MunifTanjim/nui.nvim",
        },
        opts = {
            presets = {
                bottom_search = false,        -- use a classic bottom cmdline for search
                command_palette = true,       -- position the cmdline and popupmenu together
                long_message_to_split = true, -- long messages will be sent to a split
                inc_rename = false,           -- enables an input dialog for inc-rename.nvim
                lsp_doc_border = true,        -- add a border to hover docs and signature help
            },
        }
    },
    {
        'nanozuki/tabby.nvim',
        config = function()
            vim.o.showtabline = 2

            require('tabby').setup({
                preset = 'active_wins_at_end',
                option = {
                    theme = {
                        fill = 'TabLineFill',       -- tabline background
                        head = 'TabLine',           -- head element highlight
                        current_tab = 'TabLineSel', -- current tab label highlight
                        tab = 'TabLine',            -- other tab label highlight
                        win = 'TabLine',            -- window highlight
                        tail = 'TabLine',           -- tail element highlight
                    },
                    nerdfont = true,                -- whether use nerdfont
                    lualine_theme = nil,            -- lualine theme name
                    buf_name = {
                        mode = 'unique',            -- or 'relative', 'tail', 'shorten'
                    },
                },
            })
        end,
    },


    -- colorschemes
    unpack(theme_specs),
}
