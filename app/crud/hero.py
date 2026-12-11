from sqlmodel import Field, SQLModel

class HeroBase(SQLModel):
    name: str = Field(index=True)
    age: int | None = Field(default=None, index=True)

class Hero(HeroBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    secret_name: str

class HeroPublic(HeroBase):
    id: int

class HeroCreate(HeroBase):
    secret_name: str

# `HeroUpdate` overwrites `name` and `age` to make them optional (`| None = None`)
# for partial updates (`PATCH`).
#
# In `HeroBase`, `name: str` is required (non-nullable), and `age` has
# `index=True` inherited from `HeroBase`. For an update schema (`HeroUpdate`),
# clients shouldn't have to send every field—they should be able to update only
# `secret_name`, only `age`, or only `name` without getting a 422 validation
# error for omitting required fields.

class HeroUpdate(HeroBase):
    name: str | None = None
    age: int | None = None
    secret_name: str | None = None
